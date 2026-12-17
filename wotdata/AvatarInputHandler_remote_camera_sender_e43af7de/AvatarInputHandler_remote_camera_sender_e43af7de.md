# AvatarInputHandler.remote_camera_sender runtime API

- Module: AvatarInputHandler.remote_camera_sender
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:17Z
- Symbols: 191
- Resources: 0

## Runtime symbols

### AvatarInputHandler.remote_camera_sender

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ArcadeAimingSystem", 
    "ArcadeControlMode", 
    "ArtyAimingSystem", 
    "ArtyControlMode", 
    "BigWorld", 
    "CTRL_MODES", 
    "DualGunAimingSystem", 
    "DualGunControlMode", 
    "InputHandlerCommand", 
    "MapCaseControlModeBase", 
    "RemoteCameraSender", 
    "SniperAimingSystem", 
    "SniperControlMode", 
    "StrategicAimingSystem", 
    "StrategicControlMode", 
    "TwinGunAimingSystem", 
    "TwinGunControlMode", 
    "absolute_import", 
    "g_systemEvents", 
    "weakref"
  ]
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addVolumeGroup", 
    "adjustDistanceFromFocus", 
    "aimMatrix", 
    "cursorShouldCheckCollisions", 
    "distanceFromFocus", 
    "enable", 
    "focusOnPos", 
    "getDesiredShotPoint", 
    "getPivotSettings", 
    "getShotPoint", 
    "getThirdPersonShotPoint", 
    "getZoom", 
    "handleMovement", 
    "idealMatrix", 
    "initAdvancedCollider", 
    "pitch", 
    "positionAboveVehicleProv", 
    "setAimingLimits", 
    "setAnglesRange", 
    "setDynamicCollisions", 
    "setMinDistanceForShotPointCalc", 
    "setPivotSettings", 
    "update", 
    "vehicleMProv", 
    "yaw"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.addVolumeGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addVolumeGroup(self: BigWorld.ArcadeAimingSystem, arg0: ColliderVolumeGroup) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addVolumeGroup(self: BigWorld.ArcadeAimingSystem, arg0: ColliderVolumeGroup) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.adjustDistanceFromFocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

adjustDistanceFromFocus(self: BigWorld.ArcadeAimingSystem, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "adjustDistanceFromFocus(self: BigWorld.ArcadeAimingSystem, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.aimMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.cursorShouldCheckCollisions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cursorShouldCheckCollisions(self: BigWorld.ArcadeAimingSystem, shouldCheckCollisions: bool = True) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cursorShouldCheckCollisions(self: BigWorld.ArcadeAimingSystem, shouldCheckCollisions: bool = True) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.distanceFromFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.ArcadeAimingSystem, targetPos: Optional[Vector3] = None, turretYaw: Optional[float] = None, gunPitch: Optional[float] = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.ArcadeAimingSystem, targetPos: Optional[Vector3] = None, turretYaw: Optional[float] = None, gunPitch: Optional[float] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.ArcadeAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "focusOnPos(self: BigWorld.ArcadeAimingSystem, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDesiredShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getPivotSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPivotSettings(self: BigWorld.ArcadeAimingSystem) -> Tuple[float, float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getPivotSettings(self: BigWorld.ArcadeAimingSystem) -> Tuple[float, float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getThirdPersonShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getThirdPersonShotPoint(self: BigWorld.ArcadeAimingSystem) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getThirdPersonShotPoint(self: BigWorld.ArcadeAimingSystem) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.ArcadeAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getZoom(self: BigWorld.ArcadeAimingSystem) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.idealMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.initAdvancedCollider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

initAdvancedCollider(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "initAdvancedCollider(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.positionAboveVehicleProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setAimingLimits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setAimingLimits(self: BigWorld.ArcadeAimingSystem, limits: Optional[Vector2] = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setAimingLimits(self: BigWorld.ArcadeAimingSystem, limits: Optional[Vector2] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setAnglesRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setAnglesRange(self: BigWorld.ArcadeAimingSystem, arg0: Tuple[float, float]) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setAnglesRange(self: BigWorld.ArcadeAimingSystem, arg0: Tuple[float, float]) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setDynamicCollisions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDynamicCollisions(self: BigWorld.ArcadeAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setDynamicCollisions(self: BigWorld.ArcadeAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setMinDistanceForShotPointCalc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMinDistanceForShotPointCalc(self: BigWorld.ArcadeAimingSystem, distance: Optional[float] = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setMinDistanceForShotPointCalc(self: BigWorld.ArcadeAimingSystem, distance: Optional[float] = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setPivotSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPivotSettings(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPivotSettings(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.ArcadeAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.ArcadeAimingSystem, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ArcadeControlMode__activateAlternateMode", 
    "_ArcadeControlMode__getSpgAlternativeMode", 
    "_ArcadeControlMode__multiGunCollisions", 
    "_ArcadeControlMode__settingsCore", 
    "_setupCamera", 
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "postmortemCamParams", 
    "setForcedGuiControlMode", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode._ArcadeControlMode__activateAlternateMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "bByScroll"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.postmortemCamParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode"
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArcadeControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "aimMatrix", 
    "aimPoint", 
    "direction", 
    "getDesiredShotPoint", 
    "hitPoint"
  ], 
  "bases": [
    "BigWorld.BaseStrategicAimingSystem"
  ]
}

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.aimMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.aimPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.ArtyAimingSystem, terrainOnlyCheck: bool = False) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDesiredShotPoint(self: BigWorld.ArtyAimingSystem, terrainOnlyCheck: bool = False) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.hitPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.ArtyControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TRAJECTORY_UPDATE_INTERVAL", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._TrajectoryControlMode"
  ]
}

### AvatarInputHandler.remote_camera_sender.ArtyControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.ArtyControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.ArtyControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getShotPoint", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "onActiveGunChanged", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setTransitionTime", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: BigWorld.DualGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: BigWorld.DualGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.DualGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.DualGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.DualGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.DualGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enableAutoRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableAutoRotation(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableAutoRotation(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enableHorizontalStabilizerRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableHorizontalStabilizerRuntime(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableHorizontalStabilizerRuntime(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.DualGunAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "focusOnPos(self: BigWorld.DualGunAimingSystem, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.forceFullStabilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceFullStabilization(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceFullStabilization(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDesiredShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.DualGunAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getZoom(self: BigWorld.DualGunAimingSystem) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.DualGunAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.DualGunAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.onActiveGunChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onActiveGunChanged(self: BigWorld.DualGunAimingSystem, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onActiveGunChanged(self: BigWorld.DualGunAimingSystem, arg0: int, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: BigWorld.DualGunAimingSystem, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: BigWorld.DualGunAimingSystem, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.DualGunAimingSystem, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideZoom(self: BigWorld.DualGunAimingSystem, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.resetIdealDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetIdealDirection(self: BigWorld.DualGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetIdealDirection(self: BigWorld.DualGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.setTransitionTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTransitionTime(arg0: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setTransitionTime(arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.DualGunAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.DualGunAimingSystem, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CAMERA_CLS", 
    "_onActiveGunsChanged", 
    "alwaysReceiveKeyEvents", 
    "handleKeyEvent", 
    "setForcedGuiControlMode"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.MultiGunGunControlMode"
  ]
}

### AvatarInputHandler.remote_camera_sender.DualGunControlMode._onActiveGunsChanged

- Kind: method
- Signature: (self, activeGuns, switchDelay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "activeGuns", 
      "switchDelay"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.DualGunControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.DualGunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.InputHandlerCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### AvatarInputHandler.remote_camera_sender.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.InputHandlerCommand", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/input_handler_command.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "MODE_NAME", 
    "_AIM_MODE", 
    "_DISTANCE", 
    "_MODE_NAME", 
    "_MapCaseControlModeBase__getDesiredShotPoint", 
    "_MapCaseControlModeBase__tick", 
    "_PREFERED_POSITION", 
    "_ZOOMSWICHER_STATE", 
    "_clearAimingLimits", 
    "_createCamera", 
    "_dynamicObjectsCache", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera", 
    "_processSelection", 
    "_setAimingLimits", 
    "acceptsArcadeState", 
    "activateEquipment", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "deactivateCallback", 
    "destroy", 
    "disable", 
    "enable", 
    "equipmentID", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isManualBind", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "prevCtlMode", 
    "setAimingMode", 
    "setGUIVisible", 
    "turnOff", 
    "updateGunMarker"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._MapCaseControlModeBase__getDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._MapCaseControlModeBase__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._clearAimingLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:Math.Vector2>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._getCameraDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._getPreferedPositionOnQuit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._initCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._setAimingLimits

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.acceptsArcadeState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.activateEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "equipmentID", 
      "preferredPos"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16395, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.equipmentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 972, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreAimingMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase"
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.turnOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sendStopEquipment"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "markerType", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/MapCaseMode.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.RemoteCameraSender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RemoteCameraSender__sendCameraData", 
    "destroy"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.remote_camera_sender.RemoteCameraSender._RemoteCameraSender__sendCameraData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.RemoteCameraSender", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/remote_camera_sender.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.RemoteCameraSender.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.RemoteCameraSender", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/remote_camera_sender.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getHullLockSetting", 
    "getShotPoint", 
    "getStabilizerSettings", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "hullLockSetting", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setHullLockSetting", 
    "setStabilizerSettings", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enableAutoRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enableHorizontalStabilizerRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.forceFullStabilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getHullLockSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getHullLockSetting() -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getHullLockSetting() -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getStabilizerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStabilizerSettings() -> Tuple[bool, bool]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getStabilizerSettings() -> Tuple[bool, bool]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.resetIdealDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.setHullLockSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setHullLockSetting(arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setHullLockSetting(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.setStabilizerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setStabilizerSettings(arg0: bool, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setStabilizerSettings(arg0: bool, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.SniperAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.SniperAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.SniperAimingSystem, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BinocularsModeDesc", 
    "_BINOCULARS_MODE_SUFFIX", 
    "_LENS_EFFECTS_ENABLED", 
    "_SniperControlMode__guiSessionProvider", 
    "_SniperControlMode__isFullStabilizationRequired", 
    "_SniperControlMode__onDescriptorDevicesChanged", 
    "_SniperControlMode__setupBinoculars", 
    "_setupCamera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableLensEffects", 
    "enableSwitchAutorotationMode", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onAutorotationChanged", 
    "onChangeControlModeByScroll", 
    "onRecreateDevice", 
    "onSiegeStateChanged", 
    "recreateCamera", 
    "setForcedGuiControlMode", 
    "setObservedVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__isFullStabilizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__setupBinoculars

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDestroy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.enableLensEffects

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.onChangeControlModeByScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "switchToClosestDist"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.onSiegeStateChanged

- Kind: method
- Signature: (self, _, newState, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "newState", 
      "__"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.recreateCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.SniperControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clampMinimalAimingRadius", 
    "disable", 
    "getCamYaw", 
    "handleMovement", 
    "setParallaxModeEnabled", 
    "updateTargetPos", 
    "updateYaw"
  ], 
  "bases": [
    "BigWorld.BaseStrategicAimingSystem"
  ]
}

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.clampMinimalAimingRadius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clampMinimalAimingRadius(self: BigWorld.StrategicAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clampMinimalAimingRadius(self: BigWorld.StrategicAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.StrategicAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.StrategicAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.getCamYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getCamYaw(self: BigWorld.StrategicAimingSystem) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getCamYaw(self: BigWorld.StrategicAimingSystem) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.StrategicAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.StrategicAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.setParallaxModeEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParallaxModeEnabled(self: BigWorld.StrategicAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setParallaxModeEnabled(self: BigWorld.StrategicAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.updateTargetPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateTargetPos(self: BigWorld.StrategicAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "updateTargetPos(self: BigWorld.StrategicAimingSystem, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.updateYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateYaw(self: BigWorld.StrategicAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "updateYaw(self: BigWorld.StrategicAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StrategicControlMode__handleRepeatKeyEvent", 
    "_TRAJECTORY_UPDATE_INTERVAL", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._TrajectoryControlMode"
  ]
}

### AvatarInputHandler.remote_camera_sender.StrategicControlMode._StrategicControlMode__handleRepeatKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.StrategicControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.StrategicControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getShotPoint", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "onActiveGunChanged", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setTransitionTime", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.DualGunAimingSystem"
  ]
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: BigWorld.TwinGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.TwinGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.TwinGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.TwinGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enableAutoRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableAutoRotation(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableAutoRotation(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enableHorizontalStabilizerRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableHorizontalStabilizerRuntime(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableHorizontalStabilizerRuntime(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.TwinGunAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "focusOnPos(self: BigWorld.TwinGunAimingSystem, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.forceFullStabilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceFullStabilization(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceFullStabilization(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDesiredShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.TwinGunAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getZoom(self: BigWorld.TwinGunAimingSystem) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.TwinGunAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.TwinGunAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.onActiveGunChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onActiveGunChanged(self: BigWorld.TwinGunAimingSystem, arg0: List[int], arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onActiveGunChanged(self: BigWorld.TwinGunAimingSystem, arg0: List[int], arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: BigWorld.TwinGunAimingSystem, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: BigWorld.TwinGunAimingSystem, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.TwinGunAimingSystem, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideZoom(self: BigWorld.TwinGunAimingSystem, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.resetIdealDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetIdealDirection(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetIdealDirection(self: BigWorld.TwinGunAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.setTransitionTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTransitionTime(arg0: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setTransitionTime(arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem"
}

### AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.TwinGunAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.TwinGunAimingSystem, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.remote_camera_sender.TwinGunControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CAMERA_CLS", 
    "_onActiveGunsChanged"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.MultiGunGunControlMode"
  ]
}

### AvatarInputHandler.remote_camera_sender.TwinGunControlMode._onActiveGunsChanged

- Kind: method
- Signature: (self, activeGuns, switchDelay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.remote_camera_sender.TwinGunControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "activeGuns", 
      "switchDelay"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.remote_camera_sender.g_systemEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "onDependencyConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onFestivityConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDependenciesReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBeforeSend", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "system_events.SystemEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.addVolumeGroup (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.adjustDistanceFromFocus (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.cursorShouldCheckCollisions (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getThirdPersonShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.initAdvancedCollider (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setAnglesRange (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setMinDistanceForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.distanceFromFocus (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.idealMatrix (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.pitch (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.positionAboveVehicleProv (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem.yaw (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeAimingSystem — INHERITS → BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.create (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArcadeControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.aimPoint (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.direction (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.ArtyAimingSystem.hitPoint (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.ArtyAimingSystem — INHERITS → BigWorld.BaseStrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.ArtyControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArtyControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArtyControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.ArtyControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.ArtyControlMode — INHERITS → AvatarInputHandler.control_modes._TrajectoryControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.onActiveGunChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.setTransitionTime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.DualGunAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.DualGunAimingSystem — INHERITS → BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.DualGunControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.DualGunControlMode — INHERITS → AvatarInputHandler.control_modes.MultiGunGunControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._MapCaseControlModeBase__getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._MapCaseControlModeBase__tick (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._clearAimingLimits (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._createCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._getCameraDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._getPreferedPositionOnQuit (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._initCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._processSelection (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase._setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.activateEquipment (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.create (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.isManualBind (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.turnOff (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.acceptsArcadeState (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.aimingMode (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.camera (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.equipmentID (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase.isEnabled (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.MapCaseControlModeBase — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.RemoteCameraSender — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.RemoteCameraSender._RemoteCameraSender__sendCameraData (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.RemoteCameraSender — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.RemoteCameraSender.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.RemoteCameraSender — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.setHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.setStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.SniperAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.SniperAimingSystem — INHERITS → BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__isFullStabilizationRequired (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode._SniperControlMode__setupBinoculars (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.create (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.enableLensEffects (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.recreateCamera (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.SniperControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.SniperControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.clampMinimalAimingRadius (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.getCamYaw (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.setParallaxModeEnabled (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.updateTargetPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicAimingSystem.updateYaw (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicAimingSystem — INHERITS → BigWorld.BaseStrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.StrategicControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicControlMode._StrategicControlMode__handleRepeatKeyEvent (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.StrategicControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.StrategicControlMode — INHERITS → AvatarInputHandler.control_modes._TrajectoryControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.onActiveGunChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.setTransitionTime (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.remote_camera_sender.TwinGunAimingSystem — INHERITS → BigWorld.DualGunAimingSystem (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender.TwinGunControlMode — DECLARES_METHOD → AvatarInputHandler.remote_camera_sender.TwinGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.remote_camera_sender.TwinGunControlMode — INHERITS → AvatarInputHandler.control_modes.MultiGunGunControlMode (Runtime class __bases__)
- AvatarInputHandler.remote_camera_sender — EXPOSES_RUNTIME_INSTANCE → system_events.SystemEvents (Instance found in module global namespace)
- AvatarInputHandler.remote_camera_sender — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.remote_camera_sender — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:17Z | runtime_introspection | Read-only REPL inventory: 191 symbols and 193 relationships.

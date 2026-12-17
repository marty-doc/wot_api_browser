# gui.subhangar.subhangar_observer runtime API

- Module: gui.subhangar.subhangar_observer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:14Z
- Symbols: 113
- Resources: 0

## Runtime symbols

### gui.subhangar.subhangar_observer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BaseStateObserver", 
    "CGF", 
    "Hangar", 
    "HangarCameraSystem", 
    "IHangarSpace", 
    "Math", 
    "ResMgr", 
    "SubhangarActivationConfig", 
    "SubhangarObserver", 
    "SubhangarStateGroupConfigProvider", 
    "T", 
    "_CONFIG_PATH", 
    "_GroupConfig", 
    "_SubhangarConfig", 
    "_logger", 
    "dependency", 
    "first", 
    "getVehicleAABB", 
    "hangarVehicleAABB", 
    "logging", 
    "namedtuple", 
    "selectItemByTankSize", 
    "selectItemByTankSizeBase", 
    "typing"
  ]
}

### gui.subhangar.subhangar_observer.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.subhangar.subhangar_observer.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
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

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shiftComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "prevCameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevMatrix", 
      "targetMatrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enableRotation", 
      "enableZoom"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "targetPos", 
      "yaw", 
      "pitch", 
      "distance", 
      "duration", 
      "distConstraints"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "0", 
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraComponent"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "duration", 
      "resetRotation", 
      "resetDistance"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "dofParams"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "name", 
      "instantly", 
      "resetTransform", 
      "forceUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "instantly", 
      "resetTransform"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.HangarCameraSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hangar_camera_manager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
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

### gui.subhangar.subhangar_observer.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.IHangarSpace"
}

### gui.subhangar.subhangar_observer.SubhangarActivationConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SubhangarActivationConfig(subHangar, state, cameraMover, environmentName)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cameraMover", 
    "environmentName", 
    "state", 
    "subHangar"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.subhangar.subhangar_observer.SubhangarActivationConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.SubhangarActivationConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SubhangarActivationConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.SubhangarActivationConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SubhangarActivationConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.subhangar.subhangar_observer.SubhangarActivationConfig.cameraMover

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

### gui.subhangar.subhangar_observer.SubhangarActivationConfig.environmentName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

### gui.subhangar.subhangar_observer.SubhangarActivationConfig.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

### gui.subhangar.subhangar_observer.SubhangarActivationConfig.subHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarActivationConfig"
}

### gui.subhangar.subhangar_observer.SubhangarObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SubhangarObserver__configureSubHangars", 
    "_SubhangarObserver__hangarSpace", 
    "_SubhangarObserver__navigationsFinished", 
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### gui.subhangar.subhangar_observer.SubhangarObserver._SubhangarObserver__configureSubHangars

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.SubhangarObserver._SubhangarObserver__navigationsFinished

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.SubhangarObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.SubhangarObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.SubhangarObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.SubhangarObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_state_groups.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer._CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.subhangar.subhangar_observer._GroupConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_GroupConfig(name, defaultCamera)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "defaultCamera", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.subhangar.subhangar_observer._GroupConfig._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer._GroupConfig._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _GroupConfig object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer._GroupConfig._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _GroupConfig object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.subhangar.subhangar_observer._GroupConfig.defaultCamera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig"
}

### gui.subhangar.subhangar_observer._GroupConfig.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.subhangar.subhangar_observer._GroupConfig"
}

### gui.subhangar.subhangar_observer._SubhangarConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getStates", 
    "_parseConfig", 
    "getGroups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.subhangar.subhangar_observer._SubhangarConfig._getStates

- Kind: method
- Signature: (self, rawString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer._SubhangarConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawString"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer._SubhangarConfig._parseConfig

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer._SubhangarConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer._SubhangarConfig.getGroups

- Kind: method
- Signature: (self, stateGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.subhangar.subhangar_observer._SubhangarConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateGroups"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer._logger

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

### gui.subhangar.subhangar_observer.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.getVehicleAABB

- Kind: function
- Signature: (collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "collisions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.hangarVehicleAABB

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.subhangar.subhangar_observer.selectItemByTankSize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankSizeLowerBounds", 
      "items", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.subhangar.subhangar_observer.selectItemByTankSizeBase

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tankSizeLowerBounds", 
      "items", 
      "default", 
      "aabb"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.subhangar.subhangar_observer.BaseStateObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.BaseStateObserver.clear (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.subhangar.subhangar_observer.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.activateCamera (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.cameraExists (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.moveCamera (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.setMinDist (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.switchToTank (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.tick (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — DECLARES_METHOD → gui.subhangar.subhangar_observer.HangarCameraSystem.update (Runtime class dictionary)
- gui.subhangar.subhangar_observer.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.destroy (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.init (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_METHOD → gui.subhangar.subhangar_observer.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.inited (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.isPremium (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.space (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.spaceID (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.spacePath (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.subhangar.subhangar_observer.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarActivationConfig._asdict (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarActivationConfig._make (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarActivationConfig._replace (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.SubhangarActivationConfig.cameraMover (Runtime property descriptor)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.SubhangarActivationConfig.environmentName (Runtime property descriptor)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.SubhangarActivationConfig.state (Runtime property descriptor)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig — DECLARES_PROPERTY → gui.subhangar.subhangar_observer.SubhangarActivationConfig.subHangar (Runtime property descriptor)
- gui.subhangar.subhangar_observer.SubhangarActivationConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.subhangar.subhangar_observer.SubhangarObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarObserver._SubhangarObserver__configureSubHangars (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarObserver._SubhangarObserver__navigationsFinished (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarObserver.clear (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarObserver.isObservingState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarObserver.onEnterState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarObserver.onExitState (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider — DECLARES_METHOD → gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider.getSubhangarStateGroupConfig (Runtime class dictionary)
- gui.subhangar.subhangar_observer.SubhangarStateGroupConfigProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_observer._GroupConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer._GroupConfig._asdict (Runtime class dictionary)
- gui.subhangar.subhangar_observer._GroupConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer._GroupConfig._make (Runtime class dictionary)
- gui.subhangar.subhangar_observer._GroupConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer._GroupConfig._replace (Runtime class dictionary)
- gui.subhangar.subhangar_observer._GroupConfig — DECLARES_PROPERTY → gui.subhangar.subhangar_observer._GroupConfig.defaultCamera (Runtime property descriptor)
- gui.subhangar.subhangar_observer._GroupConfig — DECLARES_PROPERTY → gui.subhangar.subhangar_observer._GroupConfig.name (Runtime property descriptor)
- gui.subhangar.subhangar_observer._GroupConfig — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.subhangar.subhangar_observer._SubhangarConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer._SubhangarConfig._getStates (Runtime class dictionary)
- gui.subhangar.subhangar_observer._SubhangarConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer._SubhangarConfig._parseConfig (Runtime class dictionary)
- gui.subhangar.subhangar_observer._SubhangarConfig — DECLARES_METHOD → gui.subhangar.subhangar_observer._SubhangarConfig.getGroups (Runtime class dictionary)
- gui.subhangar.subhangar_observer._SubhangarConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.subhangar.subhangar_observer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.subhangar.subhangar_observer — IMPORTS → CGF (Runtime module namespace reference)
- gui.subhangar.subhangar_observer — IMPORTS → Hangar (Runtime module namespace reference)
- gui.subhangar.subhangar_observer — IMPORTS → Math (Runtime module namespace reference)
- gui.subhangar.subhangar_observer — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.subhangar.subhangar_observer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.subhangar.subhangar_observer — IMPORTS → logging (Runtime module namespace reference)
- gui.subhangar.subhangar_observer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:14Z | runtime_introspection | Read-only REPL inventory: 113 symbols and 112 relationships.

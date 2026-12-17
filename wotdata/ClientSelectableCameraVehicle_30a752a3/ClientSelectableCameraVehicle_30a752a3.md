# ClientSelectableCameraVehicle runtime API

- Module: ClientSelectableCameraVehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:48Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### ClientSelectableCameraVehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ClientSelectableCameraObject", 
    "ClientSelectableCameraVehicle", 
    "EdgeHighlightComponent", 
    "HangarVehicleAppearance", 
    "Math", 
    "ModelStates", 
    "TankPartIndexes", 
    "_VehicleTransformParams", 
    "absolute_import", 
    "hangarCFG", 
    "namedtuple", 
    "stripOptionalDeviceFromVehicleCompactDescr"
  ]
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "clickedObject", 
      "cameraName", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate

- Kind: method
- Signature: (self, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "desc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "yaw", 
      "shadowModelYOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl

- Kind: method
- Signature: (self, targetPos, rotateYPR, shadowModelYOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetPos", 
      "rotateYPR", 
      "shadowModelYOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._addEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._createAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._delEdgeDetect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._getModelHeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleRefreshed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._resetVehicleModelTransform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._setVehicleModelTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetPos", 
      "rotateYPR", 
      "shadowModelYOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.isVehicleLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle"
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.recreateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "typeDescriptor", 
      "state", 
      "callback", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "undamaged", 
      "", 
      ""
    ], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.setSelectable

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleCustomization

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.ClientSelectableCameraVehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraVehicle.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "colorIndex", 
    "drawMode", 
    "isFilled", 
    "playersTank"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent.colorIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent.drawMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent.isFilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

### ClientSelectableCameraVehicle.EdgeHighlightComponent.playersTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.EdgeHighlightComponent"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 98, 
  "attribute_names": [
    "_HangarVehicleAppearance__ROOT_NODE_NAME", 
    "_HangarVehicleAppearance__applyAttachmentsVisibility", 
    "_HangarVehicleAppearance__applyCustomization", 
    "_HangarVehicleAppearance__applyToAnchorLocation", 
    "_HangarVehicleAppearance__assembleModel", 
    "_HangarVehicleAppearance__clearCustomLogicComponents", 
    "_HangarVehicleAppearance__correctTurretYaw", 
    "_HangarVehicleAppearance__doFinalSetup", 
    "_HangarVehicleAppearance__fireResourcesLoadedEvent", 
    "_HangarVehicleAppearance__getAnchorHelper", 
    "_HangarVehicleAppearance__getAnchorHelperById", 
    "_HangarVehicleAppearance__getAttachedPartIdx", 
    "_HangarVehicleAppearance__getDecalCorners", 
    "_HangarVehicleAppearance__getEmblemAnchorHelper", 
    "_HangarVehicleAppearance__getGunNode", 
    "_HangarVehicleAppearance__getHullCentralPoint", 
    "_HangarVehicleAppearance__getStyleProgressionOutfitData", 
    "_HangarVehicleAppearance__getTurretYawForAnchor", 
    "_HangarVehicleAppearance__handleAttachmentsUpdated", 
    "_HangarVehicleAppearance__handleEntityUpdated", 
    "_HangarVehicleAppearance__initAnchorsHelpers", 
    "_HangarVehicleAppearance__initAnchorsParams", 
    "_HangarVehicleAppearance__onAnimatorsLoaded", 
    "_HangarVehicleAppearance__onAttachmentLoaded", 
    "_HangarVehicleAppearance__onClanDBIDRetrieved", 
    "_HangarVehicleAppearance__onItemsCacheSyncCompleted", 
    "_HangarVehicleAppearance__onResourcesLoaded", 
    "_HangarVehicleAppearance__onSettingsChanged", 
    "_HangarVehicleAppearance__onVehicleChanged", 
    "_HangarVehicleAppearance__reload", 
    "_HangarVehicleAppearance__reloadShadowManagerTarget", 
    "_HangarVehicleAppearance__setGunMatrix", 
    "_HangarVehicleAppearance__setupModel", 
    "_HangarVehicleAppearance__startBuild", 
    "_HangarVehicleAppearance__updateAnchorHelperWithId", 
    "_HangarVehicleAppearance__updateAnchorsParams", 
    "_HangarVehicleAppearance__updateCamouflage", 
    "_HangarVehicleAppearance__updateCustomLogicComponents", 
    "_HangarVehicleAppearance__updateDecals", 
    "_HangarVehicleAppearance__updatePaint", 
    "_HangarVehicleAppearance__updateProjectionDecals", 
    "_HangarVehicleAppearance__updateStyleProgression", 
    "_cameraPartsIdx", 
    "_connectCollider", 
    "_getActiveOutfit", 
    "_getColliderType", 
    "_getGunPitch", 
    "_getThisVehicleDossierInsigniaRank", 
    "_getTurretYaw", 
    "_initDirtComponent", 
    "_recreateLinks", 
    "_reloadColliderType", 
    "_requestClanDBIDForStickers", 
    "_reset", 
    "attachments", 
    "collisions", 
    "compoundModel", 
    "computeFullVehicleLength", 
    "computeVehicleHeight", 
    "computeVehicleLength", 
    "customizationService", 
    "destroy", 
    "fakeShadowDefinedInHullTexture", 
    "fashion", 
    "fashions", 
    "filter", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getGunPitch", 
    "getVehicleCentralPoint", 
    "id", 
    "isCompositionReady", 
    "isDestroyed", 
    "isLoaded", 
    "isReady", 
    "itemsCache", 
    "itemsFactory", 
    "loadState", 
    "modelsSetParams", 
    "onActivate", 
    "outfit", 
    "recreate", 
    "recreateRequired", 
    "refresh", 
    "remove", 
    "rotateGunForAngle", 
    "rotateGunToDefault", 
    "rotateTurretForAnchor", 
    "setCompositionReady", 
    "settingsCore", 
    "slotPrefabs", 
    "turretAndGunAngles", 
    "typeDescriptor", 
    "updateAnchorsParams", 
    "updateAttachments", 
    "updateCustomization", 
    "vehicleState", 
    "vehicleStickers"
  ], 
  "bases": [
    "cgf_client_common.prefab_loader.PrefabLoader"
  ]
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization

- Kind: method
- Signature: (self, outfit, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation

- Kind: method
- Signature: (self, anchorLocation, transform)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorLocation", 
      "transform"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents

- Kind: method
- Signature: (self, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw

- Kind: method
- Signature: (self, anchorHelper, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorHelper", 
      "defaultYaw"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "anchor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById

- Kind: method
- Signature: (self, anchorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "anchorId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx

- Kind: method
- Signature: (self, position, normal, tankPartIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "normal", 
      "tankPartIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners

- Kind: method
- Signature: (self, position, direction, up, slotDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "direction", 
      "up", 
      "slotDescriptor"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper

- Kind: method
- Signature: (self, anchor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "anchor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor

- Kind: method
- Signature: (self, anchorId, defaultYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorId", 
      "defaultYaw"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded

- Kind: method
- Signature: (self, buildInd, outfit, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "buildInd", 
      "outfit", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded

- Kind: method
- Signature: (self, attachment, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "attachment", 
      "objects", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved

- Kind: method
- Signature: (self, _, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "clanID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted

- Kind: method
- Signature: (self, updateReason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateReason", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded

- Kind: method
- Signature: (self, buildInd, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buildInd", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reload

- Kind: method
- Signature: (self, vDesc, vState, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vDesc", 
      "vState", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix

- Kind: method
- Signature: (self, gunMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunMatrix"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setupModel

- Kind: method
- Signature: (self, buildIdx, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buildIdx", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__startBuild

- Kind: method
- Signature: (self, vDesc, vState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vDesc", 
      "vState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId

- Kind: method
- Signature: (self, anchorId, newAnchorHelper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorId", 
      "newAnchorHelper"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams

- Kind: method
- Signature: (self, tankPartsToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankPartsToUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._cameraPartsIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._connectCollider

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getActiveOutfit

- Kind: method
- Signature: (self, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vDesc"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getColliderType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._getTurretYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._initDirtComponent

- Kind: method
- Signature: (self, dirtComponent, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dirtComponent", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._recreateLinks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._reloadColliderType

- Kind: method
- Signature: (self, state, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._requestClanDBIDForStickers

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.attachments

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.collisions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.compoundModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeFullVehicleLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleHeight

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleLength

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fakeShadowDefinedInHullTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fashion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.fashions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getCentralPointForArea

- Kind: method
- Signature: (self, areaIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaIdx"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getGunPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.getVehicleCentralPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isCompositionReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.loadState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.modelsSetParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.onActivate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.outfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.recreate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vDesc", 
      "vState", 
      "callback", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.recreateRequired

- Kind: method
- Signature: (self, newOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newOutfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.refresh

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.remove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunForAngle

- Kind: method
- Signature: (self, gunPitchAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunPitchAngle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateTurretForAnchor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "anchorId", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.8"
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.setCompositionReady

- Kind: method
- Signature: (self, ready)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ready"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.slotPrefabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.typeDescriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAnchorsParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankPartsToUpdate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAttachments

- Kind: method
- Signature: (self, prevAttachments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevAttachments"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.updateCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "callback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/hangar_vehicle_appearance.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleStickers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle.HangarVehicleAppearance"
}

### ClientSelectableCameraVehicle.ModelStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DESTROYED", 
    "EXPLODED", 
    "UNDAMAGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ClientSelectableCameraVehicle.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### ClientSelectableCameraVehicle.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle._VehicleTransformParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_VehicleTransformParams(targetPos, rotateYPR, shadowModelYOffset)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "rotateYPR", 
    "shadowModelYOffset", 
    "targetPos"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### ClientSelectableCameraVehicle._VehicleTransformParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams", 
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

### ClientSelectableCameraVehicle._VehicleTransformParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _VehicleTransformParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams", 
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

### ClientSelectableCameraVehicle._VehicleTransformParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _VehicleTransformParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams", 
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

### ClientSelectableCameraVehicle._VehicleTransformParams.rotateYPR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle._VehicleTransformParams.shadowModelYOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle._VehicleTransformParams.targetPos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ClientSelectableCameraVehicle._VehicleTransformParams"
}

### ClientSelectableCameraVehicle.hangarCFG

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/ClientHangarSpace.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ClientSelectableCameraVehicle.namedtuple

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

### ClientSelectableCameraVehicle.stripOptionalDeviceFromVehicleCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5219, 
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

- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.setState (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — DECLARES_PROPERTY → ClientSelectableCameraVehicle.ClientSelectableCameraObject.state (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__createFakeShadow (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__descriptorRequiresRecreate (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__isHighlightable (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__restoreTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setFakeShadowModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__setVehicleModelTransformImpl (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._ClientSelectableCameraVehicle__updateFakeShadowAccordingToAppearance (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._addEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._createAppearance (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._delEdgeDetect (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._getModelHeight (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._onVehicleRefreshed (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._resetVehicleModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle._setVehicleModelTransform (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onEnterWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.onLeaveWorld (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.prerequisites (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.recreateVehicle (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.removeVehicle (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.setSelectable (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_METHOD → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.updateVehicleDescriptor (Runtime class dictionary)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_PROPERTY → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.appearance (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — DECLARES_PROPERTY → ClientSelectableCameraVehicle.ClientSelectableCameraVehicle.isVehicleLoaded (Runtime property descriptor)
- ClientSelectableCameraVehicle.ClientSelectableCameraVehicle — INHERITS → ClientSelectableCameraObject.ClientSelectableCameraObject (Runtime class __bases__)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — DECLARES_PROPERTY → ClientSelectableCameraVehicle.EdgeHighlightComponent.colorIndex (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — DECLARES_PROPERTY → ClientSelectableCameraVehicle.EdgeHighlightComponent.drawMode (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — DECLARES_PROPERTY → ClientSelectableCameraVehicle.EdgeHighlightComponent.isFilled (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — DECLARES_PROPERTY → ClientSelectableCameraVehicle.EdgeHighlightComponent.playersTank (Runtime property descriptor)
- ClientSelectableCameraVehicle.EdgeHighlightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyAttachmentsVisibility (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__applyToAnchorLocation (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__assembleModel (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__clearCustomLogicComponents (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__correctTurretYaw (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__doFinalSetup (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__fireResourcesLoadedEvent (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelper (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAnchorHelperById (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getAttachedPartIdx (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getDecalCorners (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getEmblemAnchorHelper (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getGunNode (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getHullCentralPoint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getStyleProgressionOutfitData (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__getTurretYawForAnchor (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleAttachmentsUpdated (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__handleEntityUpdated (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsHelpers (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__initAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAnimatorsLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onAttachmentLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onClanDBIDRetrieved (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onItemsCacheSyncCompleted (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onResourcesLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onSettingsChanged (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__onVehicleChanged (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reload (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__reloadShadowManagerTarget (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setGunMatrix (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__setupModel (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__startBuild (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorHelperWithId (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCamouflage (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateCustomLogicComponents (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateDecals (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updatePaint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateProjectionDecals (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._HangarVehicleAppearance__updateStyleProgression (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._connectCollider (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getActiveOutfit (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getColliderType (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getGunPitch (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getThisVehicleDossierInsigniaRank (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._getTurretYaw (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._initDirtComponent (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._recreateLinks (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._reloadColliderType (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._requestClanDBIDForStickers (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance._reset (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.computeFullVehicleLength (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleHeight (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.computeVehicleLength (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.destroy (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.getAnchorParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.getCentralPointForArea (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.getGunPitch (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.getVehicleCentralPoint (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.isLoaded (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.isReady (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.onActivate (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.recreate (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.recreateRequired (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.refresh (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.remove (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunForAngle (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateGunToDefault (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.rotateTurretForAnchor (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.setCompositionReady (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAnchorsParams (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.updateAttachments (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_METHOD → ClientSelectableCameraVehicle.HangarVehicleAppearance.updateCustomization (Runtime class dictionary)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance._cameraPartsIdx (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.attachments (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.collisions (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.compoundModel (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.fakeShadowDefinedInHullTexture (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.fashion (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.fashions (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.filter (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.id (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.isCompositionReady (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.isDestroyed (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.loadState (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.modelsSetParams (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.outfit (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.slotPrefabs (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.typeDescriptor (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleState (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — DECLARES_PROPERTY → ClientSelectableCameraVehicle.HangarVehicleAppearance.vehicleStickers (Runtime property descriptor)
- ClientSelectableCameraVehicle.HangarVehicleAppearance — INHERITS → cgf_client_common.prefab_loader.PrefabLoader (Runtime class __bases__)
- ClientSelectableCameraVehicle.ModelStates — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraVehicle.TankPartIndexes — DECLARES_METHOD → ClientSelectableCameraVehicle.TankPartIndexes.getName (Runtime class dictionary)
- ClientSelectableCameraVehicle.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_METHOD → ClientSelectableCameraVehicle._VehicleTransformParams._asdict (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_METHOD → ClientSelectableCameraVehicle._VehicleTransformParams._make (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_METHOD → ClientSelectableCameraVehicle._VehicleTransformParams._replace (Runtime class dictionary)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_PROPERTY → ClientSelectableCameraVehicle._VehicleTransformParams.rotateYPR (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_PROPERTY → ClientSelectableCameraVehicle._VehicleTransformParams.shadowModelYOffset (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams — DECLARES_PROPERTY → ClientSelectableCameraVehicle._VehicleTransformParams.targetPos (Runtime property descriptor)
- ClientSelectableCameraVehicle._VehicleTransformParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- ClientSelectableCameraVehicle — IMPORTS → BigWorld (Runtime module namespace reference)
- ClientSelectableCameraVehicle — IMPORTS → CGF (Runtime module namespace reference)
- ClientSelectableCameraVehicle — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:48Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 147 relationships.

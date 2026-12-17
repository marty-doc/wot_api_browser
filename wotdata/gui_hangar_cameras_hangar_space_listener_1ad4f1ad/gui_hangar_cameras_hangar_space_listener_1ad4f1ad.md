# gui.hangar_cameras.hangar_space_listener runtime API

- Module: gui.hangar_cameras.hangar_space_listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:41Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.hangar_space_listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "HangarSpaceListener", 
    "IHangarSpace", 
    "dependency"
  ]
}

### gui.hangar_cameras.hangar_space_listener.HangarSpaceListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_activate", 
    "_deactivate", 
    "destroy", 
    "hangarSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_space_listener.HangarSpaceListener._activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.HangarSpaceListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_space_listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_space_listener.HangarSpaceListener._deactivate

- Kind: method
- Signature: (self, inited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.HangarSpaceListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inited"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_space_listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_space_listener.HangarSpaceListener.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.HangarSpaceListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_space_listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace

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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace", 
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

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

### gui.hangar_cameras.hangar_space_listener.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_space_listener.IHangarSpace"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_cameras.hangar_space_listener.HangarSpaceListener — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.HangarSpaceListener._activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.HangarSpaceListener — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.HangarSpaceListener._deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.HangarSpaceListener — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.HangarSpaceListener.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.HangarSpaceListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_METHOD → gui.hangar_cameras.hangar_space_listener.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.inited (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.isPremium (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.space (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.spaceID (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.spacePath (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — DECLARES_PROPERTY → gui.hangar_cameras.hangar_space_listener.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.hangar_cameras.hangar_space_listener.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_space_listener — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:41Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 37 relationships.

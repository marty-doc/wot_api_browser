# gui.shared.utils.hangar_space_reloader runtime API

- Module: gui.shared.utils.hangar_space_reloader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:13Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.shared.utils.hangar_space_reloader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ErrorFlags", 
    "HangarSpaceReloader", 
    "IHangarSpace", 
    "IHangarSpaceReloader", 
    "Waiting", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getGfImagePath", 
    "logging"
  ]
}

### gui.shared.utils.hangar_space_reloader.ErrorFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALREADY_PROCESSING_RELOAD", 
    "DUPLICATE_REQUEST", 
    "HANGAR_NOT_READY", 
    "INVALID_NAME", 
    "NONE", 
    "SPACE_PATH_NOT_INITED", 
    "WAITING_FOR_SPACE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_HangarSpaceReloader__hideWaiting", 
    "_HangarSpaceReloader__onHangarSpaceLoaded", 
    "_HangarSpaceReloader__onSpaceDestroy", 
    "buildHangarSpacePath", 
    "changeHangarSpace", 
    "destroy", 
    "hangarSpace", 
    "hangarSpacePath", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.IHangarSpaceReloader"
  ]
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/hangar_space_reloader.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__onHangarSpaceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/hangar_space_reloader.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__onSpaceDestroy

- Kind: method
- Signature: (self, inited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/hangar_space_reloader.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.buildHangarSpacePath

- Kind: method
- Signature: (spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "spaceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/hangar_space_reloader.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.changeHangarSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "spaceName", 
      "visibilityMask", 
      "waitingMessage", 
      "backgroundImage", 
      "actionChange", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/utils/hangar_space_reloader.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/hangar_space_reloader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.hangarSpacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader"
}

### gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.HangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/hangar_space_reloader.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace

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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace", 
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

### gui.shared.utils.hangar_space_reloader.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpace"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "changeHangarSpace", 
    "destroy", 
    "hangarSpacePath", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.changeHangarSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "spaceName", 
      "visibilityMask", 
      "waitingMessage", 
      "backgroundImage", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.hangarSpacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader"
}

### gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.shared.utils.hangar_space_reloader.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.hangar_space_reloader.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.hangar_space_reloader._logger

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

### gui.shared.utils.hangar_space_reloader.getGfImagePath

- Kind: function
- Signature: (imgPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "imgPath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/offers/__init__.py", 
    "first_line": 7, 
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

- gui.shared.utils.hangar_space_reloader.ErrorFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__hideWaiting (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__onHangarSpaceLoaded (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.HangarSpaceReloader._HangarSpaceReloader__onSpaceDestroy (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.buildHangarSpacePath (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.changeHangarSpace (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.destroy (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.init (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.HangarSpaceReloader.hangarSpacePath (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.HangarSpaceReloader — INHERITS → skeletons.gui.shared.utils.IHangarSpaceReloader (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.changeHangarSpace (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.destroy (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.init (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader.hangarSpacePath (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpaceReloader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.destroy (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.init (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.inited (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.isPremium (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.space (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceID (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.spacePath (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — DECLARES_PROPERTY → gui.shared.utils.hangar_space_reloader.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.shared.utils.hangar_space_reloader.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.cancelCallback (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.close (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.getWaiting (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.getWaitingView (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.hide (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.isOpened (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.isResumeLocked (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.isSuspended (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.isVisible (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.resume (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.rollback (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.show (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.snapshort (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — DECLARES_METHOD → gui.shared.utils.hangar_space_reloader.Waiting.suspend (Runtime class dictionary)
- gui.shared.utils.hangar_space_reloader.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.hangar_space_reloader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.hangar_space_reloader — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.hangar_space_reloader — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:13Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 67 relationships.

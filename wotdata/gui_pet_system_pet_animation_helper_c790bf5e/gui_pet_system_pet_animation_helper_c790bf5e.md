# gui.pet_system.pet_animation_helper runtime API

- Module: gui.pet_system.pet_animation_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:11Z
- Symbols: 130
- Resources: 0

## Runtime symbols

### gui.pet_system.pet_animation_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AnimationStateName", 
    "CallbackDelayer", 
    "Event", 
    "EventManager", 
    "IHangarSpace", 
    "IPetSystemController", 
    "PET_LOGIN_TIME_DELAY", 
    "PET_MOVE_TO_STORAGE_TIME_DELAY", 
    "PetPlaceName", 
    "PetPrefabProxy", 
    "PetStateBehavior", 
    "PetStaticTrigger", 
    "PetTrigger", 
    "StoragePrefabProxy", 
    "StorageStaticTrigger", 
    "SynergyItem", 
    "dependency"
  ]
}

### gui.pet_system.pet_animation_helper.AnimationStateName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DISABLED", 
    "HIDDEN", 
    "PROMOTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.pet_system.pet_animation_helper.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.pet_system.pet_animation_helper.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.pet_system.pet_animation_helper.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.pet_system.pet_animation_helper.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.EventManager"
}

### gui.pet_system.pet_animation_helper.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IHangarSpace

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

### gui.pet_system.pet_animation_helper.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace", 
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

### gui.pet_system.pet_animation_helper.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IHangarSpace"
}

### gui.pet_system.pet_animation_helper.IPetSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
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

### gui.pet_system.pet_animation_helper.IPetSystemController.addPetDev

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "synergyPoints", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.buyPet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.canInteractInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.IPetSystemController.changePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.checkBonusCapsForPetBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.commandSender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getActiveEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getActivePet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getAvailableBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getAvailableNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getGeneralConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetEventConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetIDInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetSynergyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getPetsPromoConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getStateBehavior

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getUnlockedAndPromoPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.getUnlockedPets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.haveActivePromotion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.IPetSystemController.isFirstClickEnable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.isInEventFullscreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.IPetSystemController.isInStorage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.IPetSystemController.isPetInHangarPromoting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.onStorageEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.onStorageExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.petInHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.IPetSystemController.petProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.IPetSystemController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.IPetSystemController.selectActivePet

- Kind: method
- Signature: (self, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "petID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.selectPetName

- Kind: method
- Signature: (self, petID, nameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.selectPetStateBehavior

- Kind: method
- Signature: (self, stateBehavior)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateBehavior"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.sendFirstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.showEventView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/pet_system.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.IPetSystemController.storageProxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.IPetSystemController"
}

### gui.pet_system.pet_animation_helper.PET_LOGIN_TIME_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.pet_system.pet_animation_helper.PET_MOVE_TO_STORAGE_TIME_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.pet_system.pet_animation_helper.PetPlaceName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PetPrefabProxy__onMoveToStorage", 
    "cameraIdle", 
    "clear", 
    "closeEventScreen", 
    "exitStorage", 
    "firstClick", 
    "getPlaceName", 
    "gotMedal", 
    "hangarSpace", 
    "login", 
    "moveToStorage", 
    "onServerSettingsChanged", 
    "openEventScreen", 
    "petPrefabState", 
    "petStaticTrigger", 
    "petSynergyLevel", 
    "placeName", 
    "setPetStaticTrigger", 
    "setPlaceName", 
    "setPrefabStateName", 
    "setSynergyLevel", 
    "stopMoveToStorage", 
    "triggerAnimation", 
    "updateClientDiff"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy._PetPrefabProxy__onMoveToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.cameraIdle

- Kind: method
- Signature: (self, isAFK)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAFK"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.closeEventScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.exitStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.firstClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.getPlaceName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInStorage"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.gotMedal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.login

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.moveToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.onServerSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.openEventScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.petPrefabState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.petStaticTrigger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.petSynergyLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.placeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy"
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.setPetStaticTrigger

- Kind: method
- Signature: (self, staticTrigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "staticTrigger"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.setPlaceName

- Kind: method
- Signature: (self, placeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "placeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.setPrefabStateName

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.setSynergyLevel

- Kind: method
- Signature: (self, synergyLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "synergyLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.stopMoveToStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.triggerAnimation

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetPrefabProxy.updateClientDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.PetPrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.PetStateBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "BASIC", 
    "CALM", 
    "HIDDEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.PetStaticTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AFK", 
    "EVENT", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.PetTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "FIRST_CLICK", 
    "FROM_EVENT_SCREEN", 
    "FROM_STORAGE", 
    "LOGIN", 
    "MEDAL", 
    "PBH_HIGHLIGHT", 
    "TO_EVENT_SCREEN", 
    "TO_STORAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.StoragePrefabProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "onServerSettingsChanged", 
    "setStorageStaticTrigger", 
    "storageStaticTrigger", 
    "updateClientDiff"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.onServerSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.setStorageStaticTrigger

- Kind: method
- Signature: (self, staticTrigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "staticTrigger"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.storageStaticTrigger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy"
}

### gui.pet_system.pet_animation_helper.StoragePrefabProxy.updateClientDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.StoragePrefabProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_animation_helper.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.StorageStaticTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DISABLED", 
    "EMPTY", 
    "IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.SynergyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getSynergyLevel", 
    "getSynergyLevels", 
    "getSynergyPoints", 
    "getSynergyProgression", 
    "isFirstClickSynergyAvailable", 
    "isMaxSynergyLevel", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.pet_animation_helper.SynergyItem.getSynergyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.SynergyItem.getSynergyLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.SynergyItem.getSynergyPoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.SynergyItem.getSynergyProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.SynergyItem.isFirstClickSynergyAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.pet_system.pet_animation_helper.SynergyItem.isMaxSynergyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.pet_animation_helper.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 44, 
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

- gui.pet_system.pet_animation_helper.AnimationStateName — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.CallbackDelayer — DECLARES_METHOD → gui.pet_system.pet_animation_helper.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer — DECLARES_METHOD → gui.pet_system.pet_animation_helper.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer — DECLARES_METHOD → gui.pet_system.pet_animation_helper.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer — DECLARES_METHOD → gui.pet_system.pet_animation_helper.CallbackDelayer.destroy (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer — DECLARES_METHOD → gui.pet_system.pet_animation_helper.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer — DECLARES_METHOD → gui.pet_system.pet_animation_helper.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.EventManager — DECLARES_METHOD → gui.pet_system.pet_animation_helper.EventManager.clear (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.EventManager — DECLARES_METHOD → gui.pet_system.pet_animation_helper.EventManager.register (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.EventManager — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.EventManager.hasAnyListener (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.Event — DECLARES_METHOD → gui.pet_system.pet_animation_helper.Event.clear (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.destroy (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.init (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.inited (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.isPremium (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.space (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.spaceID (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.spacePath (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.buyPet (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.changePet (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_METHOD → gui.pet_system.pet_animation_helper.IPetSystemController.showEventView (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.commandSender (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.petProxy (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.requester (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.IPetSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.PetPlaceName — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy._PetPrefabProxy__onMoveToStorage (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.cameraIdle (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.clear (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.closeEventScreen (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.exitStorage (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.firstClick (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.getPlaceName (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.gotMedal (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.login (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.moveToStorage (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.openEventScreen (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.setPetStaticTrigger (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.setPlaceName (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.setPrefabStateName (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.setSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.stopMoveToStorage (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.triggerAnimation (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.PetPrefabProxy.updateClientDiff (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.PetPrefabProxy.petPrefabState (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.PetPrefabProxy.petStaticTrigger (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.PetPrefabProxy.petSynergyLevel (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.PetPrefabProxy.placeName (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.PetPrefabProxy — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.PetStateBehavior — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.PetStaticTrigger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.PetTrigger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.StoragePrefabProxy.clear (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.StoragePrefabProxy.onServerSettingsChanged (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.StoragePrefabProxy.setStorageStaticTrigger (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy — DECLARES_METHOD → gui.pet_system.pet_animation_helper.StoragePrefabProxy.updateClientDiff (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy — DECLARES_PROPERTY → gui.pet_system.pet_animation_helper.StoragePrefabProxy.storageStaticTrigger (Runtime property descriptor)
- gui.pet_system.pet_animation_helper.StoragePrefabProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.StorageStaticTrigger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.pet_animation_helper.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.pet_animation_helper.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.pet_animation_helper.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.pet_animation_helper.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.pet_animation_helper.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem — DECLARES_METHOD → gui.pet_system.pet_animation_helper.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.pet_system.pet_animation_helper.SynergyItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.pet_animation_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:11Z | runtime_introspection | Read-only REPL inventory: 130 symbols and 128 relationships.

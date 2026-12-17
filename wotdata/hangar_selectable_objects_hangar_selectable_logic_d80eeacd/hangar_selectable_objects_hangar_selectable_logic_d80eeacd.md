# hangar_selectable_objects.hangar_selectable_logic runtime API

- Module: hangar_selectable_objects.hangar_selectable_logic
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:03Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### hangar_selectable_objects.hangar_selectable_logic

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseSelectableLogic", 
    "BigWorld", 
    "HangarSelectableLogic", 
    "IHangarSpace", 
    "ISelectableObject", 
    "SoundGroups", 
    "Waiting", 
    "absolute_import", 
    "dependency"
  ]
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseSelectableLogic__callbackRef", 
    "_callbackMethodCall", 
    "_filterEntity", 
    "_hangarSpace", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.interfaces.ISelectableLogic"
  ]
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._callbackMethodCall

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCursorOver3dScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/hangar_selectable_objects/base_selectable_logic.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarSelectableLogic__fade3DEntity", 
    "_HangarSelectableLogic__hangarSpace", 
    "_HangarSelectableLogic__highlight3DEntity", 
    "_HangarSelectableLogic__onMouseEnter", 
    "_filterEntity", 
    "_onMouseDown", 
    "_onMouseEnter", 
    "_onMouseExit", 
    "_onMouseUp", 
    "_onNotifyCursorOver3dScene", 
    "fini", 
    "init"
  ], 
  "bases": [
    "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
  ]
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCursorOver3dScene"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/hangar_selectable_objects/hangar_selectable_logic.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace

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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace", 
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

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "enabled", 
    "onMouseClick", 
    "onMouseDown", 
    "onMouseUp", 
    "setEnable", 
    "setHighlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject"
}

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.setEnable

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.setHighlight

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.ISelectableObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/hangar_selectable_objects/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hangar_selectable_objects.hangar_selectable_logic.Waiting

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

### hangar_selectable_objects.hangar_selectable_logic.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

### hangar_selectable_objects.hangar_selectable_logic.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.hangar_selectable_logic.Waiting", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._callbackMethodCall (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.BaseSelectableLogic — INHERITS → hangar_selectable_objects.interfaces.ISelectableLogic (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__fade3DEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__highlight3DEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._HangarSelectableLogic__onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.HangarSelectableLogic — INHERITS → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.destroy (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getAnchorParams (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.init (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.refreshSpace (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.removeVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceLoading (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicle (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.inited (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isModelLoaded (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isPremium (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.space (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceID (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spaceInited (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.spacePath (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.videoCameraController (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.IHangarSpace.visibilityMask (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseClick (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.setEnable (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.setHighlight (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject — DECLARES_PROPERTY → hangar_selectable_objects.hangar_selectable_logic.ISelectableObject.enabled (Runtime property descriptor)
- hangar_selectable_objects.hangar_selectable_logic.ISelectableObject — INHERITS → __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting._Waiting__getWaiting (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.cancelCallback (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.close (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.getSuspendedWaiting (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.getWaiting (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.getWaitingView (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.hide (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.isOpened (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.isResumeLocked (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.isSuspended (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.isVisible (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.resume (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.rollback (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.show (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.snapshort (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — DECLARES_METHOD → hangar_selectable_objects.hangar_selectable_logic.Waiting.suspend (Runtime class dictionary)
- hangar_selectable_objects.hangar_selectable_logic.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.hangar_selectable_logic — IMPORTS → BigWorld (Runtime module namespace reference)
- hangar_selectable_objects.hangar_selectable_logic — IMPORTS → SoundGroups (Runtime module namespace reference)
- hangar_selectable_objects.hangar_selectable_logic — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:03Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 81 relationships.

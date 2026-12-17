# cgf_components.hover_component runtime API

- Module: cgf_components.hover_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:34Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### cgf_components.hover_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CameraCollideComponent", 
    "ColliderTypes", 
    "CollisionFlags", 
    "ComponentProperty", 
    "Event", 
    "GUI", 
    "HoverGroupTrackerComponent", 
    "HoverSystem", 
    "IHangarSpace", 
    "IS_CLIENT", 
    "IsHoveredComponent", 
    "SelectionComponent", 
    "VSEComponent", 
    "absolute_import", 
    "cameras", 
    "dependency", 
    "registerComponent"
  ]
}

### cgf_components.hover_component.CameraCollideComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isColliding"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hover_component.CameraCollideComponent.isColliding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.CameraCollideComponent"
}

### cgf_components.hover_component.ColliderTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DYNAMIC_COLLIDER", 
    "DYNAMIC_FLAG", 
    "HANGAR_FLAG", 
    "HANGAR_PLAYER_VEHICLE_COLLIDER", 
    "HANGAR_VEHICLE_COLLIDER", 
    "PLATOON_VEHICLE_COLLIDER", 
    "PLAYER_FLAG", 
    "PLAYER_VEHICLE_COLLIDER", 
    "TANK_FLAG", 
    "VEHICLE_COLLIDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_component.CollisionFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_component.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.ComponentProperty"
}

### cgf_components.hover_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.ComponentProperty"
}

### cgf_components.hover_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hover_component.ComponentProperty"
}

### cgf_components.hover_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.hover_component.ComponentProperty"
}

### cgf_components.hover_component.HoverGroupTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addHoveredGO", 
    "domain", 
    "editorTitle", 
    "group", 
    "removeHoveredGO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_component.HoverGroupTrackerComponent.addHoveredGO

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverGroupTrackerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.HoverGroupTrackerComponent.removeHoveredGO

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverGroupTrackerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.HoverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CameraCollideAccess", 
    "HoverAccess", 
    "HoverIterate", 
    "HoveredActivated", 
    "HoveredDeactivated", 
    "Reactions", 
    "SelectionAccess", 
    "SelectionDeactivated", 
    "_HoverSystem__getGameObjectUnderCursor", 
    "_MAX_PICK_RAY_LEN", 
    "_hangarSpace", 
    "onIsHoveredAdded", 
    "onIsHoveredRemoved", 
    "onIsSelectableRemoved", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.hover_component.HoverSystem._HoverSystem__getGameObjectUnderCursor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.HoverSystem.onIsHoveredAdded

- Kind: method
- Signature: (self, vseComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vseComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.HoverSystem.onIsHoveredRemoved

- Kind: method
- Signature: (self, vseComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vseComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.HoverSystem.onIsSelectableRemoved

- Kind: method
- Signature: (self, gameObject, hoverAccess, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameObject", 
      "hoverAccess", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.HoverSystem.tick

- Kind: method
- Signature: (self, queue, hoverAccess, hoverStateChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queue", 
      "hoverAccess", 
      "hoverStateChanged"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.HoverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/hover_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.hover_component.IHangarSpace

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

### cgf_components.hover_component.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace", 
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

### cgf_components.hover_component.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.hover_component.IsHoveredComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_component.SelectionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "highlight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.hover_component.VSEComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "context", 
    "setInputParameter", 
    "setOptionalInputParam", 
    "setVariables", 
    "start", 
    "stop", 
    "triggerEvent"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.hover_component.VSEComponent.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.hover_component.VSEComponent"
}

### cgf_components.hover_component.VSEComponent.setInputParameter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setInputParameter(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.hover_component.VSEComponent.setOptionalInputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.hover_component.VSEComponent.setVariables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.hover_component.VSEComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "start(self: GenericComponents.VSEComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.hover_component.VSEComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: GenericComponents.VSEComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.hover_component.VSEComponent.triggerEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool\n", 
    "kind": "native_callable"
  }
}

### cgf_components.hover_component.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- cgf_components.hover_component.CameraCollideComponent — DECLARES_PROPERTY → cgf_components.hover_component.CameraCollideComponent.isColliding (Runtime property descriptor)
- cgf_components.hover_component.CameraCollideComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hover_component.ColliderTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_component.CollisionFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_component.ComponentProperty — DECLARES_METHOD → cgf_components.hover_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.hover_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.hover_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.hover_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.hover_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.hover_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.hover_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.hover_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.hover_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.hover_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_component.HoverGroupTrackerComponent — DECLARES_METHOD → cgf_components.hover_component.HoverGroupTrackerComponent.addHoveredGO (Runtime class dictionary)
- cgf_components.hover_component.HoverGroupTrackerComponent — DECLARES_METHOD → cgf_components.hover_component.HoverGroupTrackerComponent.removeHoveredGO (Runtime class dictionary)
- cgf_components.hover_component.HoverGroupTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_component.HoverSystem — DECLARES_METHOD → cgf_components.hover_component.HoverSystem._HoverSystem__getGameObjectUnderCursor (Runtime class dictionary)
- cgf_components.hover_component.HoverSystem — DECLARES_METHOD → cgf_components.hover_component.HoverSystem.onIsHoveredAdded (Runtime class dictionary)
- cgf_components.hover_component.HoverSystem — DECLARES_METHOD → cgf_components.hover_component.HoverSystem.onIsHoveredRemoved (Runtime class dictionary)
- cgf_components.hover_component.HoverSystem — DECLARES_METHOD → cgf_components.hover_component.HoverSystem.onIsSelectableRemoved (Runtime class dictionary)
- cgf_components.hover_component.HoverSystem — DECLARES_METHOD → cgf_components.hover_component.HoverSystem.tick (Runtime class dictionary)
- cgf_components.hover_component.HoverSystem — DECLARES_METHOD → cgf_components.hover_component.HoverSystem.update (Runtime class dictionary)
- cgf_components.hover_component.HoverSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.destroy (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.getAnchorParams (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.init (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.refreshSpace (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.removeVehicle (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.spaceLoading (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.updateVehicle (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_METHOD → cgf_components.hover_component.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.inited (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.isModelLoaded (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.isPremium (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.space (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.spaceID (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.spaceInited (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.spacePath (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.videoCameraController (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — DECLARES_PROPERTY → cgf_components.hover_component.IHangarSpace.visibilityMask (Runtime property descriptor)
- cgf_components.hover_component.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_component.IsHoveredComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_component.SelectionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.hover_component.VSEComponent — DECLARES_METHOD → cgf_components.hover_component.VSEComponent.setInputParameter (Runtime class dictionary)
- cgf_components.hover_component.VSEComponent — DECLARES_METHOD → cgf_components.hover_component.VSEComponent.setOptionalInputParam (Runtime class dictionary)
- cgf_components.hover_component.VSEComponent — DECLARES_METHOD → cgf_components.hover_component.VSEComponent.setVariables (Runtime class dictionary)
- cgf_components.hover_component.VSEComponent — DECLARES_METHOD → cgf_components.hover_component.VSEComponent.start (Runtime class dictionary)
- cgf_components.hover_component.VSEComponent — DECLARES_METHOD → cgf_components.hover_component.VSEComponent.stop (Runtime class dictionary)
- cgf_components.hover_component.VSEComponent — DECLARES_METHOD → cgf_components.hover_component.VSEComponent.triggerEvent (Runtime class dictionary)
- cgf_components.hover_component.VSEComponent — DECLARES_PROPERTY → cgf_components.hover_component.VSEComponent.context (Runtime property descriptor)
- cgf_components.hover_component.VSEComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.hover_component — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- cgf_components.hover_component — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.hover_component — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.hover_component — IMPORTS → Event (Runtime module namespace reference)
- cgf_components.hover_component — IMPORTS → GUI (Runtime module namespace reference)
- cgf_components.hover_component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:34Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 68 relationships.

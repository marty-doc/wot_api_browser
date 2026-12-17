# vehicle_systems.components.insignia_stickers_receiver_component runtime API

- Module: vehicle_systems.components.insignia_stickers_receiver_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:19Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### vehicle_systems.components.insignia_stickers_receiver_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "GenericComponents", 
    "GpuDecals", 
    "IHangarSpace", 
    "IS_EDITOR", 
    "Insignia", 
    "InsigniaStickersReceiverComponent", 
    "InsigniaStickersReceiverSystem", 
    "Math", 
    "VehicleSlots", 
    "absolute_import", 
    "dependency", 
    "findParentVehicleAppearance", 
    "isPlayerAccount", 
    "registerComponent"
  ]
}

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty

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

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

### vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace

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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace", 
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

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace"
}

### vehicle_systems.components.insignia_stickers_receiver_component.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicle_systems.components.insignia_stickers_receiver_component.Insignia

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Indexes", 
    "NodeNames", 
    "Types"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "vehiclePart"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "InsigniaAcitvated", 
    "InsigniaIterate", 
    "Reactions", 
    "TransformAccess", 
    "attach", 
    "hangarSpace", 
    "onDecalsUpdated", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update", 
    "vehicleChanged"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.attach

- Kind: method
- Signature: (self, gameobject, vehicleStickersReceiver, gpuDecalsReceiver, dynamicModelComponent, transformComponent, transformAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "gameobject", 
      "vehicleStickersReceiver", 
      "gpuDecalsReceiver", 
      "dynamicModelComponent", 
      "transformComponent", 
      "transformAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onDecalsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.vehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/insignia_stickers_receiver_component.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.insignia_stickers_receiver_component.VehicleSlots

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CHASSIS", 
    "GUN", 
    "GUN_COLLISION", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL", 
    "TURRET", 
    "TURRET_COLLISION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### vehicle_systems.components.insignia_stickers_receiver_component.findParentVehicleAppearance

- Kind: function
- Signature: (gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_composition.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.insignia_stickers_receiver_component.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.insignia_stickers_receiver_component.registerComponent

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

- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.applyIndex (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.index (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.metadata (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.name (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty.ownerName (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.destroy (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getAnchorParams (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.init (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.refreshSpace (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.removeVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceLoading (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicle (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.inited (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isModelLoaded (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isPremium (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.space (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceID (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spaceInited (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.spacePath (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.videoCameraController (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — DECLARES_PROPERTY → vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace.visibilityMask (Runtime property descriptor)
- vehicle_systems.components.insignia_stickers_receiver_component.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.attach (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onDecalsUpdated (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onMappingLoaded (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.onMappingUnloaded (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.update (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem — DECLARES_METHOD → vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem.vehicleChanged (Runtime class dictionary)
- vehicle_systems.components.insignia_stickers_receiver_component.InsigniaStickersReceiverSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.Insignia — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component.VehicleSlots — INHERITS → enum.Enum (Runtime class __bases__)
- vehicle_systems.components.insignia_stickers_receiver_component — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.insignia_stickers_receiver_component — IMPORTS → GenericComponents (Runtime module namespace reference)
- vehicle_systems.components.insignia_stickers_receiver_component — IMPORTS → GpuDecals (Runtime module namespace reference)
- vehicle_systems.components.insignia_stickers_receiver_component — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.components.insignia_stickers_receiver_component — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:19Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 53 relationships.

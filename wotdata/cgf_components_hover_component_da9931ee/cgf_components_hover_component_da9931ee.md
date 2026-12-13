# cgf_components.hover_component runtime API

- Module: cgf_components.hover_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:26Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### cgf_components.hover_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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
  "attribute_count": 5, 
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
  "attribute_count": 14, 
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
  "attribute_count": 16, 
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
  "attribute_count": 13, 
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
  "owner_class": "cgf_components.hover_component.ComponentProperty"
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
  "attribute_count": 12, 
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
  "owner_class": "cgf_components.hover_component.HoverGroupTrackerComponent"
}

### cgf_components.hover_component.HoverGroupTrackerComponent.removeHoveredGO

- Kind: method
- Signature: (self, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverGroupTrackerComponent"
}

### cgf_components.hover_component.HoverSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "owner_class": "cgf_components.hover_component.HoverSystem"
}

### cgf_components.hover_component.HoverSystem.onIsHoveredAdded

- Kind: method
- Signature: (self, vseComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem"
}

### cgf_components.hover_component.HoverSystem.onIsHoveredRemoved

- Kind: method
- Signature: (self, vseComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem"
}

### cgf_components.hover_component.HoverSystem.onIsSelectableRemoved

- Kind: method
- Signature: (self, gameObject, hoverAccess, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem"
}

### cgf_components.hover_component.HoverSystem.tick

- Kind: method
- Signature: (self, queue, hoverAccess, hoverStateChanged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem"
}

### cgf_components.hover_component.HoverSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.HoverSystem"
}

### cgf_components.hover_component.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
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
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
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
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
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
  "owner_class": "cgf_components.hover_component.IHangarSpace"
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
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
}

### cgf_components.hover_component.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.IHangarSpace"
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
  "attribute_count": 8, 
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
  "attribute_count": 11, 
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
  "attribute_count": 11, 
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
  "owner_class": "cgf_components.hover_component.VSEComponent"
}

### cgf_components.hover_component.VSEComponent.setOptionalInputParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setOptionalInputParam(self: GenericComponents.VSEComponent, arg0: unicode, arg1: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent"
}

### cgf_components.hover_component.VSEComponent.setVariables

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVariables(self: GenericComponents.VSEComponent, arg0: BW::ScriptDict) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent"
}

### cgf_components.hover_component.VSEComponent.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

start(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent"
}

### cgf_components.hover_component.VSEComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: GenericComponents.VSEComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent"
}

### cgf_components.hover_component.VSEComponent.triggerEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

triggerEvent(self: GenericComponents.VSEComponent, arg0: unicode) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.hover_component.VSEComponent"
}

### cgf_components.hover_component.registerComponent

- Kind: function
- Signature: (cls)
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

- 2026-12-12T22:38:26Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 68 relationships.

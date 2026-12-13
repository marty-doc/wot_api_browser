# hangar_selectable_objects.base_selectable_logic runtime API

- Module: hangar_selectable_objects.base_selectable_logic
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:13Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### hangar_selectable_objects.base_selectable_logic

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseSelectableLogic", 
    "IHangarSpace", 
    "ISelectableLogic", 
    "ISelectableLogicCallback", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "weakref"
  ]
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._callbackMethodCall

- Kind: method
- Signature: (self, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace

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

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "hangar_selectable_objects.base_selectable_logic.IHangarSpace"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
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
    "__builtin__.object"
  ]
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._filterEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseEnter

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseExit

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onNotifyCursorOver3dScene

- Kind: method
- Signature: (self, isCursorOver3dScene)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogic.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogic"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onFade3DEntity", 
    "onHighlight3DEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback.onFade3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback"
}

### hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback.onHighlight3DEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback"
}

### hangar_selectable_objects.base_selectable_logic._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._callbackMethodCall (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.BaseSelectableLogic — INHERITS → hangar_selectable_objects.interfaces.ISelectableLogic (Runtime class __bases__)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.destroy (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.getAnchorParams (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.init (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.refreshSpace (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.removeVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceLoading (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicle (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.inited (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.isModelLoaded (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.isPremium (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.space (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceID (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.spaceInited (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.spacePath (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.videoCameraController (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — DECLARES_PROPERTY → hangar_selectable_objects.base_selectable_logic.IHangarSpace.visibilityMask (Runtime property descriptor)
- hangar_selectable_objects.base_selectable_logic.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback.onFade3DEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback.onHighlight3DEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogicCallback — INHERITS → __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogic._filterEntity (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseDown (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseEnter (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseExit (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onMouseUp (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogic._onNotifyCursorOver3dScene (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogic.fini (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — DECLARES_METHOD → hangar_selectable_objects.base_selectable_logic.ISelectableLogic.init (Runtime class dictionary)
- hangar_selectable_objects.base_selectable_logic.ISelectableLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- hangar_selectable_objects.base_selectable_logic — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- hangar_selectable_objects.base_selectable_logic — IMPORTS → helpers.dependency (Runtime module namespace reference)
- hangar_selectable_objects.base_selectable_logic — IMPORTS → logging (Runtime module namespace reference)
- hangar_selectable_objects.base_selectable_logic — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:13Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 58 relationships.

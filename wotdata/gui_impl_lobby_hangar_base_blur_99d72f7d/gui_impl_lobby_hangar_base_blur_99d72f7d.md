# gui.impl.lobby.hangar.base.blur runtime API

- Module: gui.impl.lobby.hangar.base.blur
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:07Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.base.blur

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IBlurController", 
    "IBlurEffect", 
    "IHangarSpace", 
    "ImmediateSceneBlurConfig", 
    "RandomHangarBlur", 
    "absolute_import", 
    "createConfig", 
    "dependency"
  ]
}

### gui.impl.lobby.hangar.base.blur.IBlurController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createBlur", 
    "getSettingsByAlias"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.base.blur.IBlurController.createBlur

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurController"
}

### gui.impl.lobby.hangar.base.blur.IBlurController.getSettingsByAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurController"
}

### gui.impl.lobby.hangar.base.blur.IBlurEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "config", 
    "disable", 
    "enable", 
    "fini", 
    "updateConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.blur.IBlurEffect.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

### gui.impl.lobby.hangar.base.blur.IBlurEffect.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

### gui.impl.lobby.hangar.base.blur.IBlurEffect.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

### gui.impl.lobby.hangar.base.blur.IBlurEffect.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

### gui.impl.lobby.hangar.base.blur.IBlurEffect.updateConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IBlurEffect"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace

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

### gui.impl.lobby.hangar.base.blur.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.blur.IHangarSpace"
}

### gui.impl.lobby.hangar.base.blur.ImmediateSceneBlurConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BLUR_CLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_RandomHangarBlur__blurCtrl", 
    "_RandomHangarBlur__handleSpaceChange", 
    "_RandomHangarBlur__hangarSpace", 
    "destroy", 
    "disable", 
    "enable", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur._RandomHangarBlur__handleSpaceChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

### gui.impl.lobby.hangar.base.blur.RandomHangarBlur.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.blur.RandomHangarBlur"
}

### gui.impl.lobby.hangar.base.blur.createConfig

- Kind: function
- Signature: (enabled=False, spaceID=0, settings=, persistent=False)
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

- gui.impl.lobby.hangar.base.blur.IBlurController — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IBlurController.createBlur (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurController — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IBlurController.getSettingsByAlias (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.IBlurEffect — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IBlurEffect.disable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurEffect — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IBlurEffect.enable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurEffect — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IBlurEffect.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurEffect — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IBlurEffect.updateConfig (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IBlurEffect — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IBlurEffect.config (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IBlurEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.blur.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.hangar.base.blur.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.ImmediateSceneBlurConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.RandomHangarBlur._RandomHangarBlur__handleSpaceChange (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.RandomHangarBlur.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.RandomHangarBlur.disable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.RandomHangarBlur.enable (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur — DECLARES_METHOD → gui.impl.lobby.hangar.base.blur.RandomHangarBlur.init (Runtime class dictionary)
- gui.impl.lobby.hangar.base.blur.RandomHangarBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.blur — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:07Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 49 relationships.

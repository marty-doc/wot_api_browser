# gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:58Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DefaultHangarState", 
    "IHangarSpace", 
    "IOverlayController", 
    "LOG_CURRENT_EXCEPTION", 
    "OverlapCtrlMixin", 
    "WindowLayer", 
    "WindowStatus", 
    "absolute_import", 
    "dependency", 
    "getLobbyStateMachine"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.DefaultHangarState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace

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

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isActive", 
    "onStateChanged", 
    "setOverlayState", 
    "waitShow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController.setOverlayState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController.waitShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_MIN_WINDOW_HEIGHT", 
    "_MIN_WINDOW_WIDTH", 
    "_OverlapCtrlMixin__ACTIVE_WINDOW_STATUSES", 
    "_OverlapCtrlMixin__RESTRICTED_LAYERS", 
    "_OverlapCtrlMixin__overlayCtrl", 
    "_finalize", 
    "_getEvents", 
    "_hangarSpace", 
    "_onOverlayStateChanged", 
    "_onSpaceCreate", 
    "_onVisibleRouteChanged", 
    "_onWindowStatusChanged", 
    "_rawUpdate", 
    "_updateAll", 
    "_updateViewModelIfNeeded", 
    "_updateWindowOverlapped", 
    "deferUpdate", 
    "hasDeferModelUpdate", 
    "initOverlapCtrl", 
    "isUpdateQueued", 
    "onWidgetUnmounted", 
    "queueUpdate", 
    "readyForAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onOverlayStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateViewModelIfNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateWindowOverlapped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.deferUpdate

- Kind: method
- Signature: (self, updMethod, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.initOverlapCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.isUpdateQueued

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.queueUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.readyForAnimations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.getLobbyStateMachine

- Kind: function
- Signature: ()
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

- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.DefaultHangarState — INHERITS → gui.impl.lobby.hangar.base.proto_states._DefaultHangarStatePrototype (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController.setOverlayState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController.waitShow (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController.isActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.IOverlayController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:58Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 58 relationships.

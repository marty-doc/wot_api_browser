# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:13Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "EntryStateWithReason", 
    "HangarVideoCameraController", 
    "IHangarSpace", 
    "SubModelPresenter", 
    "VehicleMenuModel", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "json"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseMenuEntrySubPresenter__hangarSpace", 
    "_cameraController", 
    "_getMenuEntryState", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.EntryStateWithReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HangarVideoCameraController__disableVideoCamera", 
    "_HangarVideoCameraController__enableVideoCamera", 
    "_HangarVideoCameraController__setEnabled", 
    "appLoader", 
    "destroy", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "hangarSpace", 
    "init", 
    "isEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController._HangarVideoCameraController__disableVideoCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController._HangarVideoCameraController__enableVideoCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController._HangarVideoCameraController__setEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.EntryStateWithReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController._HangarVideoCameraController__disableVideoCamera (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController._HangarVideoCameraController__enableVideoCamera (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController._HangarVideoCameraController__setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.handleKeyEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.handleMouseEvent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.HangarVideoCameraController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.VehicleMenuModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:13Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 70 relationships.

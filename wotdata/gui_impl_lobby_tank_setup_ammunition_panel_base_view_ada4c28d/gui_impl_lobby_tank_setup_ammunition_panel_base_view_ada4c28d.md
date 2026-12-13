# gui.impl.lobby.tank_setup.ammunition_panel.base_view runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_panel.base_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:44Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_panel.base_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AmmunitionPanelViewEvent", 
    "AmmunitionPanelViewModel", 
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "BaseAmmunitionPanelView", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "HangarAmmunitionPanel", 
    "IHangarSpace", 
    "IItemsCache", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "_logger", 
    "clearLastSlotAction", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_playerEvents", 
    "getHangarContextMenuData", 
    "getSlotSpecTooltipData", 
    "getSlotTooltipData", 
    "logging", 
    "prbDispatcherProperty", 
    "setLastSlotAction"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLOSE_VIEW", 
    "SECTION_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "ammunitionPanel", 
    "getAmmunitionPanelType", 
    "getIsDisabled", 
    "getIsMaintenanceEnabled", 
    "getIsReady", 
    "getLastSlotActionType", 
    "getRoleSkillSlotType", 
    "getVehicleCD", 
    "lastSlotAction", 
    "onEscKeyDown", 
    "roleSkillSlot", 
    "setIsDisabled", 
    "setIsMaintenanceEnabled", 
    "setIsReady", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.ammunitionPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getAmmunitionPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getIsMaintenanceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getLastSlotActionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getRoleSkillSlotType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getVehicleCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.lastSlotAction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.roleSkillSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.setIsMaintenanceEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.setIsReady

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.setVehicleCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_BaseAmmunitionPanelView__canChangeVehicle", 
    "_BaseAmmunitionPanelView__itemCacheChanged", 
    "_BaseAmmunitionPanelView__onVehicleChangeStarted", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_ammunitionPanel", 
    "_createAmmunitionPanel", 
    "_currentVehicleChanged", 
    "_finalize", 
    "_getBackportTooltipData", 
    "_getIsDisabled", 
    "_getIsReady", 
    "_hangarSpace", 
    "_initialize", 
    "_itemsCache", 
    "_onDequeued", 
    "_onLoaded", 
    "_onLoading", 
    "_onPanelSectionResized", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_updateView", 
    "_wasVehicleOnLoading", 
    "createContextMenu", 
    "createToolTip", 
    "destroy", 
    "onPanelSectionResized", 
    "onVehicleChanged", 
    "prbDispatcher", 
    "setHangarSwitchAnimState", 
    "setLastSlotAction", 
    "setPrbSwitching", 
    "update", 
    "vehItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__itemCacheChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._createAmmunitionPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._currentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._getIsDisabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onDequeued

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onPanelSectionResized

- Kind: method
- Signature: (self, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onPanelSectionSelected

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._updateView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.setHangarSwitchAnimState

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.setPrbSwitching

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.vehItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.Event"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HangarAmmunitionPanel__markHintUsed", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_settingsCore", 
    "onChangeSetupLayoutIndex"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel._HangarAmmunitionPanel__markHintUsed

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel.onChangeSetupLayoutIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace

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

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewFlags"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewStatus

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

### gui.impl.lobby.tank_setup.ammunition_panel.base_view._logger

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

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.clearLastSlotAction

- Kind: function
- Signature: (viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.g_currentVehicle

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

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.getHangarContextMenuData

- Kind: function
- Signature: (event, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.getSlotSpecTooltipData

- Kind: function
- Signature: (event, tooltipId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.getSlotTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.base_view.setLastSlotAction

- Kind: function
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

- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getAmmunitionPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getIsMaintenanceEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getLastSlotActionType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getRoleSkillSlotType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.getVehicleCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.setIsMaintenanceEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.setIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.setVehicleCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.ammunitionPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.lastSlotAction (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel.roleSkillSlot (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.AmmunitionPanelViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__canChangeVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__itemCacheChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__onVehicleChangeStarted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._currentVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._getIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onDequeued (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onPanelSectionResized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView._updateView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.destroy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.setHangarSwitchAnimState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.setPrbSwitching (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.vehItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.Event — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.Event.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel._HangarAmmunitionPanel__markHintUsed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel.onChangeSetupLayoutIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.HangarAmmunitionPanel — INHERITS → gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_panel.base_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:21Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 132 relationships.

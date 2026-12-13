# last_stand.gui.impl.lobby.widgets.ls_loadout runtime API

- Module: last_stand.gui.impl.lobby.widgets.ls_loadout
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:22Z
- Symbols: 205
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.widgets.ls_loadout

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AccountSettingsKeys", 
    "AmmoPanelSwitchPreset", 
    "AmmunitionPanelModel", 
    "BackportTooltipWindow", 
    "BaseSetupModel", 
    "CONSUMABLES_VIEW_ENTER", 
    "CONSUMABLES_VIEW_EXIT", 
    "ConsumableTabs", 
    "ConsumablesPresenter", 
    "EquipmentsPresenter", 
    "ExtAmmoPanelView", 
    "InstructionsPresenter", 
    "LSConsumableInteractor", 
    "LSConsumableProvider", 
    "LSHangarAmmunitionGroupsController", 
    "LSTankSetupConstants", 
    "LS_ABILITY_TOOLTIP", 
    "LS_MAIN_SHELL", 
    "LastStandConsumablesPresenter", 
    "LastStandLoadoutPresenter", 
    "LastStandPresetSwitcher", 
    "LoadoutEntityProvider", 
    "LoadoutParams", 
    "LoadoutPresenter", 
    "R", 
    "ShellsPresenter", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupConstants", 
    "TooltipData", 
    "ViewComponent", 
    "_LastStandLoadoutStatesObserver", 
    "_LoadoutStatesObserver", 
    "_PRESET_GROUP_SECTIONS", 
    "_TOOLTIPS_OVERRIDES", 
    "absolute_import", 
    "g_currentVehicle", 
    "getCurrentPreset", 
    "getSettings", 
    "playSound", 
    "showModuleInfo", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmoPanelSwitchPreset

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "PRESET_1", 
    "PRESET_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "NO_SLOT_SELECTED", 
    "_initialize", 
    "getGroups", 
    "getGroupsType", 
    "getHasVehSkillTree", 
    "getIsDisabled", 
    "getSelectedSection", 
    "getSelectedSlot", 
    "getVehicleId", 
    "onChangeSetupIndex", 
    "onOpenSlotSpecDialog", 
    "setGroups", 
    "setHasVehSkillTree", 
    "setIsDisabled", 
    "setSelectedSection", 
    "setSelectedSlot", 
    "setVehicleId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getGroupsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getHasVehSkillTree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getSelectedSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getSelectedSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getVehicleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setHasVehSkillTree

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setSelectedSection

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setSelectedSlot

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setVehicleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BackportTooltipWindow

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

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.CONSUMABLES_VIEW_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.CONSUMABLES_VIEW_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumableTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "DEFAULT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ConsumablesPresenter__onAdd", 
    "_ConsumablesPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._ConsumablesPresenter__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_EquipmentsPresenter__itemsCache", 
    "_EquipmentsPresenter__onDeconstructed", 
    "_EquipmentsPresenter__onDemountItem", 
    "_EquipmentsPresenter__onGetMoreCurrency", 
    "_EquipmentsPresenter__onUpgradeItem", 
    "_EquipmentsPresenter__onWotPlusStatusChanged", 
    "_EquipmentsPresenter__wallet", 
    "_EquipmentsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed

- Kind: method
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onDemountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "onSwitch"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.panel.ammunition.ammunition_panel_model.AmmunitionPanelModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InstructionsPresenter__onAdd", 
    "_InstructionsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._InstructionsPresenter__onAdd

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._updateInteractor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CONFIRM_ACTION", 
    "_createAutoRenewal", 
    "confirm", 
    "getCurrentLayout", 
    "getInstalledLayout", 
    "getName", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXCLUDE_TAGS", 
    "INCLUDE_TAGS", 
    "_getItemCriteria", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_getGroups", 
    "_getPreset", 
    "_guiLoader", 
    "_setPreset", 
    "finalize", 
    "setNextPreset"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._createAmmunitionBlockController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._getPreset

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._setPreset

- Kind: method
- Signature: (presetNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController.setNextPreset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LSTankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LS_ABILITY_TOOLTIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LS_MAIN_SHELL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_onLSInventoryUpdate", 
    "_onShowItemInfo", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._onLSInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_getChildComponents", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LastStandPresetSwitcher__onSwitch", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher._LastStandPresetSwitcher__onSwitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "setInteractingItem", 
    "updateDataProviderItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.setInteractingItem

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.updateDataProviderItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "groupId", 
    "sectionName", 
    "slotIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_LoadoutPresenter__canChangeVehicle", 
    "_LoadoutPresenter__createVehicleCopy", 
    "_LoadoutPresenter__createVehicleItem", 
    "_LoadoutPresenter__doChangeSetupIndex", 
    "_LoadoutPresenter__getVehicle", 
    "_LoadoutPresenter__isAmmunitionPanelDisabled", 
    "_LoadoutPresenter__isNewSetupLayoutIndexValid", 
    "_LoadoutPresenter__itemsCache", 
    "_LoadoutPresenter__loadoutController", 
    "_LoadoutPresenter__onAcceptComplete", 
    "_LoadoutPresenter__onCacheResync", 
    "_LoadoutPresenter__onChangeSetupIndex", 
    "_LoadoutPresenter__onDoLeaveAction", 
    "_LoadoutPresenter__onItemUpdated", 
    "_LoadoutPresenter__onKickedFromPrebattle", 
    "_LoadoutPresenter__onMembersUpdate", 
    "_LoadoutPresenter__onPanelSlotSelect", 
    "_LoadoutPresenter__onPrebattleLeft", 
    "_LoadoutPresenter__onRevert", 
    "_LoadoutPresenter__onSpecializationSelect", 
    "_LoadoutPresenter__onVehicleChanged", 
    "_LoadoutPresenter__platoonCtrl", 
    "_LoadoutPresenter__setCurrentSection", 
    "_LoadoutPresenter__updateModel", 
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_finalize", 
    "_getBackportTooltipData", 
    "_getChildComponents", 
    "_getEquipmentsPairs", 
    "_getEvents", 
    "_getGroupController", 
    "_getListeners", 
    "_onLoading", 
    "_recreateVehicleSetups", 
    "_updateAmmunitionGroupsController", 
    "createToolTip", 
    "getSlotSelectionObserver", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__createVehicleCopy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__createVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid

- Kind: method
- Signature: (self, hudGroupID, newLayoutIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onAcceptComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onItemUpdated

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect

- Kind: method
- Signature: (self, groupId, sectionName, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onRevert

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__setCurrentSection

- Kind: method
- Signature: (self, selectedSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._createAmmunitionGroupsController

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getEquipmentsPairs

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getGroupController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._recreateVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._updateAmmunitionGroupsController

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.getSlotSelectionObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ShellsPresenter__createShellItem", 
    "_ShellsPresenter__exchangeRates", 
    "_ShellsPresenter__fillShellItemPriceModel", 
    "_ShellsPresenter__itemsCache", 
    "_ShellsPresenter__onShellUpdate", 
    "_ShellsPresenter__updateShellItem", 
    "_ShellsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getDealPanel", 
    "_getEvents", 
    "_onSlotAction", 
    "_onSwapSlots", 
    "_setHasChanges", 
    "_updateModel", 
    "isShellState"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__createShellItem

- Kind: method
- Signature: (self, shell, installedShell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel

- Kind: method
- Signature: (self, shellItemPrice, itemPriceModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__onShellUpdate

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__updateShellItem

- Kind: method
- Signature: (self, shellModels, shellModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._setHasChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter.isShellState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TOOLTIPS_CONSTANTS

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

### last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_stateID", 
    "onEnterState", 
    "onStateChanged"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver._stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LoadoutStatesObserver__loadoutController", 
    "_stateID", 
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver._stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver"
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.g_currentVehicle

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

### last_stand.gui.impl.lobby.widgets.ls_loadout.getCurrentPreset

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.widgets.ls_loadout.showModuleInfo

- Kind: function
- Signature: (itemCD, vehicleDescr)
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

- last_stand.gui.impl.lobby.widgets.ls_loadout.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmoPanelSwitchPreset — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getGroupsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getHasVehSkillTree (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getSelectedSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getSelectedSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.getVehicleId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setHasVehSkillTree (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setSelectedSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setSelectedSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel.setVehicleId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.AmmunitionPanelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getFilterType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSlotsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.getTabsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.setSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.dealPanel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.filter (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel.tabs (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumableTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._ConsumablesPresenter__onAdd (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._onRevertItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter._updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter.createSlotActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ConsumablesPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onDemountItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._onRevertItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter._updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter.createSlotActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.EquipmentsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ExtAmmoPanelView — INHERITS → gui.impl.gen.view_models.views.lobby.loadout.panel.ammunition.ammunition_panel_model.AmmunitionPanelModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._InstructionsPresenter__onAdd (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._onRevertItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._updateInteractor (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter._updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter.createSlotActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.InstructionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.confirm (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getCurrentLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getInstalledLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getName (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.revert (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor.updateFrom (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.consumable.ConsumableInteractor (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider._getItemCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider.createSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSConsumableProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.consumable.ConsumableDeviceProvider (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._getPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController._setPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController.setNextPreset (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSHangarAmmunitionGroupsController — INHERITS → gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LSTankSetupConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._onLSInventoryUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter._onShowItemInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter.createSlotActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandConsumablesPresenter — INHERITS → gui.impl.lobby.hangar.presenters.consumables_presenter.ConsumablesPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandLoadoutPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher._LastStandPresetSwitcher__onSwitch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LastStandPresetSwitcher — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutEntityProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutParams — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__canChangeVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__createVehicleCopy (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__createVehicleItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__getVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onAcceptComplete (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onItemUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onMembersUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onRevert (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__setCurrentSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._LoadoutPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getBackportTooltipData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getEquipmentsPairs (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._recreateVehicleSetups (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._updateAmmunitionGroupsController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.getSlotSelectionObserver (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter._getGroupController (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter.prbDispatcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.LoadoutPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__createShellItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__onShellUpdate (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._ShellsPresenter__updateShellItem (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._createProvider (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._getDealPanel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._onSlotAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._onSwapSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._setHasChanges (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter._updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter.isShellState (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ShellsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._asdict (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._make (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData._replace (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.isSpecial (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.isWulfTooltip (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.specialAlias (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.specialArgs (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData.tooltip (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver.onEnterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver.onStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver._stateID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LastStandLoadoutStatesObserver — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.isObservingState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.onEnterState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver.onStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver._stateID (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.ls_loadout._LoadoutStatesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.ls_loadout — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- last_stand.gui.impl.lobby.widgets.ls_loadout — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:22Z | runtime_introspection | Read-only REPL inventory: 205 symbols and 197 relationships.

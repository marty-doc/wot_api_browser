# gui.impl.lobby.hangar.presenters.loadout_presenter_base runtime API

- Module: gui.impl.lobby.hangar.presenters.loadout_presenter_base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:05Z
- Symbols: 215
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.loadout_presenter_base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BaseDealPanel", 
    "BaseSetupModel", 
    "BattleBoosterInteractor", 
    "CACHE_SYNC_REASON", 
    "CONTROLS", 
    "ConsumableInteractor", 
    "Currency", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILoadoutController", 
    "ISettingsCore", 
    "ITankSetupCMHandler", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "OptDeviceInteractor", 
    "R", 
    "ShellInteractor", 
    "SoundGroups", 
    "TViewModel", 
    "TankSetupAsyncCommandLock", 
    "TankSetupSoundEvents", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "dependency", 
    "g_currentVehicle", 
    "logging", 
    "partial", 
    "playSound", 
    "showHangar", 
    "showModuleInfo", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.removeItem

- Kind: method
- Signature: (cls, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.updateAutoRenewalState

- Kind: method
- Signature: (cls, interactor, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel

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

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.CONTROLS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ConsumableInteractor__installedIndices", 
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.buyMore

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache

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

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.setInteractor

- Kind: method
- Signature: (self, interactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider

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

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.setInteractingItem

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.updateDataProviderItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_LoadoutPresenterBase__clearInteractor", 
    "_LoadoutPresenterBase__confirmDialogInShowing", 
    "_LoadoutPresenterBase__gui", 
    "_LoadoutPresenterBase__itemsCache", 
    "_LoadoutPresenterBase__loadoutController", 
    "_LoadoutPresenterBase__onAcceptComplete", 
    "_LoadoutPresenterBase__onApply", 
    "_LoadoutPresenterBase__onAutoRenewalChanged", 
    "_LoadoutPresenterBase__onCacheResync", 
    "_LoadoutPresenterBase__onDealCancelled", 
    "_LoadoutPresenterBase__onDealConfirmed", 
    "_LoadoutPresenterBase__onItemUpdated", 
    "_LoadoutPresenterBase__onResetItem", 
    "_LoadoutPresenterBase__onSelectItem", 
    "_LoadoutPresenterBase__onSettingsApplied", 
    "_LoadoutPresenterBase__onShowItemInfo", 
    "_LoadoutPresenterBase__onSpecializationSelect", 
    "_LoadoutPresenterBase__onUpdateFromItem", 
    "_LoadoutPresenterBase__settingsCore", 
    "_LoadoutPresenterBase__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_finalize", 
    "_getCallbacks", 
    "_getDealPanel", 
    "_getEvents", 
    "_interactor", 
    "_onCurrencyUpdate", 
    "_onDragAndDropSlots", 
    "_onLoading", 
    "_onRevert", 
    "_onRevertItem", 
    "_onSlotAction", 
    "_onSlotSelected", 
    "_onSwapSlots", 
    "_revertItem", 
    "_selectItem", 
    "_swapSlots", 
    "_updateDealPanel", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onCurrencyUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onDragAndDropSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onRevert

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSlotSelected

- Kind: method
- Signature: (self, slotIndex, sectionName, sectionSwitched)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._selectItem

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._swapSlots

- Kind: method
- Signature: (self, leftID, rightID, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateInteractor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptDeviceInteractor__canInstall", 
    "changeSlotItem", 
    "confirm", 
    "deconstructProcess", 
    "demountItem", 
    "demountProcess", 
    "getVehicleAfterInstall", 
    "revert", 
    "setItemInCurrentLayout", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateAmmunitionPanelChangedItems", 
    "updateFrom", 
    "upgradeModule"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor._OptDeviceInteractor__canInstall

- Kind: method
- Signature: (self, item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.changeSlotItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.deconstructProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.demountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.demountProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.setItemInCurrentLayout

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.updateAmmunitionPanelChangedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.upgradeModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_createAutoRenewal", 
    "_playerLayout", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "applyQuit", 
    "changeShell", 
    "changeSlotsOrderByIntCD", 
    "confirm", 
    "getChangedList", 
    "getCurrentLayout", 
    "getCurrentShellSlotID", 
    "getInstalledLayout", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "isPlayerLayout", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor._createAutoRenewal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor._resetPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.affectsTTC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.applyQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.changeShell

- Kind: method
- Signature: (self, intCD, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.changeSlotsOrderByIntCD

- Kind: method
- Signature: (self, newShellIntCDsOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getChangedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getCurrentLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getCurrentShellSlotID

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getInstalledLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getSetupLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.isPlayerLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_TankSetupAsyncCommandLock__inProcess", 
    "_lock", 
    "_unlock", 
    "isLocked", 
    "tryAsyncCommand", 
    "tryAsyncCommandWithCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock._lock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock._unlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.tryAsyncCommand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent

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

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base._logger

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

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.g_currentVehicle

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

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.showModuleInfo

- Kind: function
- Signature: (itemCD, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.wg_await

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

- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor._OptDeviceInteractor__canInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.deconstructProcess (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.demountItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.demountProcess (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.setItemInCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.updateAmmunitionPanelChangedItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.upgradeModule (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.changeShell (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.changeSlotsOrderByIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getCurrentShellSlotID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock._lock (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock._unlock (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.tryAsyncCommand (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.isLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:10Z | runtime_introspection | Read-only REPL inventory: 215 symbols and 213 relationships.
- 2026-12-13T12:24:05Z | runtime_introspection | Read-only REPL inventory: 215 symbols and 213 relationships.

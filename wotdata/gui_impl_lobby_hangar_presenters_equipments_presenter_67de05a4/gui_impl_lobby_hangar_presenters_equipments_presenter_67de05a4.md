# gui.impl.lobby.hangar.presenters.equipments_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.equipments_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:04Z
- Symbols: 202
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.equipments_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BaseSetupModel", 
    "BaseVehSectionContext", 
    "Currency", 
    "DeluxeOptDeviceProvider", 
    "EquipmentsModel", 
    "EquipmentsPresenter", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IWalletController", 
    "IWotPlusController", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "ModernisedOptDeviceProvider", 
    "OptDeviceInteractor", 
    "OptDeviceTabs", 
    "R", 
    "SetupTabTooltipView", 
    "SimpleOptDeviceProvider", 
    "SoundGroups", 
    "TankSetupConstants", 
    "TankSetupSoundEvents", 
    "TrophyOptDeviceProvider", 
    "absolute_import", 
    "dependency", 
    "partial", 
    "showDeconstructionDeviceWindow", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseVehSectionContext__slotID", 
    "slotID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext.slotID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.Currency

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.Currency"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.Currency"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.Currency"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_lobbyCtx", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getDeluxEquipments", 
    "getDeluxEquipmentsType", 
    "getEquipCoinCount", 
    "getHasChanges", 
    "getHasModernizedEquipmentToDisassemble", 
    "getModernizedEquipments", 
    "getModernizedEquipmentsType", 
    "getSimpleEquipments", 
    "getSimpleEquipmentsType", 
    "getTrophyEquipments", 
    "getTrophyEquipmentsType", 
    "onGetMoreCurrency", 
    "setDeluxEquipments", 
    "setEquipCoinCount", 
    "setHasChanges", 
    "setHasModernizedEquipmentToDisassemble", 
    "setModernizedEquipments", 
    "setSimpleEquipments", 
    "setTrophyEquipments"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getDeluxEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getDeluxEquipmentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getEquipCoinCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getHasChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getHasModernizedEquipmentToDisassemble

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getModernizedEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getModernizedEquipmentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getSimpleEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getSimpleEquipmentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getTrophyEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getTrophyEquipmentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setDeluxEquipments

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setEquipCoinCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setHasChanges

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setHasModernizedEquipmentToDisassemble

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setModernizedEquipments

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setSimpleEquipments

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setTrophyEquipments

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed

- Kind: method
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.setInteractingItem

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.updateDataProviderItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._createProvider

- Kind: method
- Signature: (self, vehInteractingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._interactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onCurrencyUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onDragAndDropSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onRevert

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onRevertItem

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSlotSelected

- Kind: method
- Signature: (self, slotIndex, sectionName, sectionSwitched)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSwapSlots

- Kind: method
- Signature: (self, actionType, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._revertItem

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._selectItem

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._swapSlots

- Kind: method
- Signature: (self, leftID, rightID, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateDealPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateInteractor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.createSlotActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_sortItems", 
    "createSlot", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._sortItems

- Kind: method
- Signature: (self, items, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider.createSlot

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor._OptDeviceInteractor__canInstall

- Kind: method
- Signature: (self, item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.changeSlotItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.deconstructProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.demountItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.demountProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.getVehicleAfterInstall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.revert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.setItemInCurrentLayout

- Kind: method
- Signature: (self, slotID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.showExitConfirmDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.swapSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.updateAmmunitionPanelChangedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.updateFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.upgradeModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED", 
    "SIMPLE", 
    "TROPHY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView._onLoading

- Kind: method
- Signature: (self, name, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupSoundEvents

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_isInstallAllowed", 
    "_sortItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._fillHighlight

- Kind: method
- Signature: (model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._getItemCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._getItemSortKey

- Kind: method
- Signature: (self, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._isInstallAllowed

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._sortItems

- Kind: method
- Signature: (self, items, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider.updateSlot

- Kind: method
- Signature: (self, model, item, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.partial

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

### gui.impl.lobby.hangar.presenters.equipments_presenter.showDeconstructionDeviceWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.wg_await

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

- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext.slotID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getDeluxEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getDeluxEquipmentsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getEquipCoinCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getHasModernizedEquipmentToDisassemble (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getModernizedEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getModernizedEquipmentsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getSimpleEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getSimpleEquipmentsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getTrophyEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getTrophyEquipmentsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setDeluxEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setEquipCoinCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setHasModernizedEquipmentToDisassemble (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setModernizedEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setSimpleEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setTrophyEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel — INHERITS → gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor._OptDeviceInteractor__canInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.deconstructProcess (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.demountItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.demountProcess (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.setItemInCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.updateAmmunitionPanelChangedItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.upgradeModule (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor — INHERITS → gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider — INHERITS → gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.equipments_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.equipments_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:09Z | runtime_introspection | Read-only REPL inventory: 202 symbols and 202 relationships.
- 2026-12-13T12:24:04Z | runtime_introspection | Read-only REPL inventory: 202 symbols and 202 relationships.

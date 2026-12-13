# gui.impl.lobby.tank_setup.tank_setup_sounds runtime API

- Module: gui.impl.lobby.tank_setup.tank_setup_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:54Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.tank_setup_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ActionSoundHelper", 
    "BaseSetupModel", 
    "BattleBoostersActionSoundHelper", 
    "CONST_CONTAINER", 
    "ConsumableActionSoundHelper", 
    "IItemsCache", 
    "OptDeviceActionSound", 
    "SoundGroups", 
    "TankSetupConstants", 
    "TankSetupSoundEvents", 
    "WWISE", 
    "dependency", 
    "first", 
    "playEnterTankSetupView", 
    "playExitTankSetupView", 
    "playOptDeviceSlotEnter", 
    "playSectionSelectSound", 
    "playSlotActionSound", 
    "playSound"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_itemsCache", 
    "playActionSound", 
    "playDemountSound", 
    "playDestroySound", 
    "playDragAndDropSound", 
    "playRevertSound", 
    "playSelectSound", 
    "playSwapSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playActionSound

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDemountSound

- Kind: method
- Signature: (cls, vehicle, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDestroySound

- Kind: method
- Signature: (cls, vehicle, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDragAndDropSound

- Kind: method
- Signature: (cls, vehicle, leftIntCD, rightIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playRevertSound

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playSelectSound

- Kind: method
- Signature: (cls, vehicle, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playSwapSound

- Kind: method
- Signature: (cls, vehicle, leftIntCD, rightIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel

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

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CREW_BOOSTER_SOUND", 
    "_playCrewBoosterSelectSound", 
    "_playOptDeviceBoosterSelectSound", 
    "playRevertSound", 
    "playSelectSound"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper._playCrewBoosterSelectSound

- Kind: method
- Signature: (cls, vehicle, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper._playOptDeviceBoosterSelectSound

- Kind: method
- Signature: (cls, vehicle, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper.playRevertSound

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper.playSelectSound

- Kind: method
- Signature: (cls, vehicle, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "playRevertSound", 
    "playSelectSound"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper.playRevertSound

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper.playSelectSound

- Kind: method
- Signature: (cls, vehicle, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache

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

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_isCategoryMatch", 
    "playDragAndDropSound", 
    "playSelectSound", 
    "playSwapSound"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper"
  ]
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound._isCategoryMatch

- Kind: method
- Signature: (cls, vehicle, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playDragAndDropSound

- Kind: method
- Signature: (cls, vehicle, leftIntCD, rightIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playSelectSound

- Kind: method
- Signature: (cls, vehicle, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playSwapSound

- Kind: method
- Signature: (cls, vehicle, leftIntCD, rightIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants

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

### gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants"
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupSoundEvents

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

### gui.impl.lobby.tank_setup.tank_setup_sounds.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.playEnterTankSetupView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.playExitTankSetupView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.playOptDeviceSlotEnter

- Kind: function
- Signature: (vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.playSectionSelectSound

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.playSlotActionSound

- Kind: function
- Signature: (setupName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.tank_setup_sounds.playSound

- Kind: function
- Signature: (eventName)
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

- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playActionSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDemountSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDestroySound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playDragAndDropSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playRevertSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper.playSwapSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper._playCrewBoosterSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper._playOptDeviceBoosterSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper.playRevertSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper.playSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.BattleBoostersActionSoundHelper — INHERITS → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper.playRevertSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper.playSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.ConsumableActionSoundHelper — INHERITS → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.tank_setup_sounds.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound._isCategoryMatch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playDragAndDropSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playSelectSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound.playSwapSound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.OptDeviceActionSound — INHERITS → gui.impl.lobby.tank_setup.tank_setup_sounds.ActionSoundHelper (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds.TankSetupSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.tank_setup_sounds — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_sounds — IMPORTS → WWISE (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.tank_setup_sounds — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:54Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 55 relationships.

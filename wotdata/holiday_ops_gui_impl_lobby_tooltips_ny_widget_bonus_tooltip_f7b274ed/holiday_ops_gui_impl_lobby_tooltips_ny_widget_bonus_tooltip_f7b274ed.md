# holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip runtime API

- Module: holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:13Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BattleBonusesConsts", 
    "EconomicBonusHelper", 
    "HoEconomicBonusModel", 
    "HoWidgetBonusTooltipModel", 
    "HolidayOpsAtmospherePresenter", 
    "IItemsCache", 
    "NyWidgetBonusTooltip", 
    "R", 
    "TooltipState", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getBonusStatus", 
    "getXpBonusNameByID", 
    "toPrettyCumulativeBonusValue", 
    "viewitems"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.BattleBonusesConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL_BONUSES_TYPES", 
    "APPLICABLE", 
    "BATTLE_BONUSES", 
    "BONUSES_SECTION", 
    "CHOOSABLE_BONUS_ID", 
    "CHOOSABLE_BONUS_NAME", 
    "CONFIG_NAME", 
    "CURRENCY_BONUSES", 
    "DEPENDENCIES", 
    "HO_CREDITS_FACTOR", 
    "HO_FREE_XP_FACTOR", 
    "HO_TANKMEN_XP_FACTOR", 
    "HO_XP_FACTOR", 
    "LEVEL_ERROR", 
    "VEHICLE_ERROR", 
    "XP_BONUSES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EconomicBonusHelper__getBonuses", 
    "_EconomicBonusHelper__getBonusesDataByCounter", 
    "_EconomicBonusHelper__itemsCache", 
    "getBonusesDataByToken", 
    "getBonusesDataInventory", 
    "getMaxBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonuses

- Kind: method
- Signature: (cls, counts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter

- Kind: method
- Signature: (cls, counter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getBonusesDataByToken

- Kind: method
- Signature: (cls, tokenID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getBonusesDataInventory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getMaxBonuses

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "setBonusName", 
    "setBonusValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.getBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.getBonusValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.setBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.setBonusValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getEconomicBonuses", 
    "getEconomicBonusesType", 
    "getLevel", 
    "getSelectedBonusName", 
    "getSelectedBonusValue", 
    "getTooltipState", 
    "setEconomicBonuses", 
    "setLevel", 
    "setSelectedBonusName", 
    "setSelectedBonusValue", 
    "setTooltipState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getEconomicBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getEconomicBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getSelectedBonusName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getSelectedBonusValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getTooltipState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setEconomicBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setSelectedBonusName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setSelectedBonusValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setTooltipState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getLevelProgress

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getNextLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getReachedLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.isMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache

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

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_NyWidgetBonusTooltip__tooltipState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.TooltipState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "LEVELERROR", 
    "NORMAL", 
    "VEHICLEERROR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl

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

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings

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

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.g_currentVehicle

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

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.getBonusStatus

- Kind: function
- Signature: (vehicle, maxReachedLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.getXpBonusNameByID

- Kind: function
- Signature: (xpBonusID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.toPrettyCumulativeBonusValue

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.BattleBonusesConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getBonusesDataByToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getBonusesDataInventory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper.getMaxBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.EconomicBonusHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.getBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.getBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.setBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel.setBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoEconomicBonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getEconomicBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getSelectedBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.getTooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setSelectedBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel.setTooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HoWidgetBonusTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.HolidayOpsAtmospherePresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.NyWidgetBonusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.TooltipState — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.tooltips.ny_widget_bonus_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:13Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 77 relationships.

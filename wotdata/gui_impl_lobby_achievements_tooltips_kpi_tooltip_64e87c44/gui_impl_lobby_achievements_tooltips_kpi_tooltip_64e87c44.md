# gui.impl.lobby.achievements.tooltips.kpi_tooltip runtime API

- Module: gui.impl.lobby.achievements.tooltips.kpi_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:47Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.impl.lobby.achievements.tooltips.kpi_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IItemsCache", 
    "KPITooltip", 
    "KPITypes", 
    "KPI_STATTS", 
    "KpiTooltipViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "getFormattedValue"
  ]
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache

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

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_KPITooltip__getStats", 
    "_KPITooltip__getVehicleInfo", 
    "_KPITooltip__itemsCache", 
    "_KPITooltip__kpiType", 
    "_KPITooltip__userId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._KPITooltip__getStats

- Kind: method
- Signature: (self, kpiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._KPITooltip__getVehicleInfo

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ASSISTANCE", 
    "BATTLES", 
    "BLOCKED", 
    "DAMAGE", 
    "DESTROYED", 
    "EXPERIENCE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getAvgValue", 
    "getIsPremiumIGR", 
    "getKpiType", 
    "getMaxValue", 
    "getTankName", 
    "setAvgValue", 
    "setIsPremiumIGR", 
    "setKpiType", 
    "setMaxValue", 
    "setTankName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getAvgValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getIsPremiumIGR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getKpiType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getMaxValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getTankName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setAvgValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setIsPremiumIGR

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setKpiType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setMaxValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setTankName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl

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

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings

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

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings"
}

### gui.impl.lobby.achievements.tooltips.kpi_tooltip.getFormattedValue

- Kind: function
- Signature: (targetValue)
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

- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._KPITooltip__getStats (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._KPITooltip__getVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KPITypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getAvgValue (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getIsPremiumIGR (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getKpiType (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getMaxValue (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.getTankName (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setAvgValue (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setIsPremiumIGR (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setKpiType (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setMaxValue (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel.setTankName (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.KpiTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.achievements.tooltips.kpi_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:47Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 52 relationships.

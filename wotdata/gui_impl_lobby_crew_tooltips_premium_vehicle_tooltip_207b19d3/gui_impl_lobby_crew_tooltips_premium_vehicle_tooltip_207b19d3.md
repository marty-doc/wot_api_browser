# gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:43Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IItemsCache", 
    "PremiumVehicleTooltip", 
    "PremiumVehicleTooltipViewModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "dependency"
  ]
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache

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

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PremiumVehicleTooltip__nation", 
    "_PremiumVehicleTooltip__vehType", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getNationName", 
    "getVehTypeName", 
    "setNationName", 
    "setVehTypeName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel.getNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel.getVehTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel.setNationName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel.setVehTypeName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl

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

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings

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

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel.getNationName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel.getVehTypeName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel.setNationName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel.setVehTypeName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.PremiumVehicleTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.premium_vehicle_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:11Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 43 relationships.

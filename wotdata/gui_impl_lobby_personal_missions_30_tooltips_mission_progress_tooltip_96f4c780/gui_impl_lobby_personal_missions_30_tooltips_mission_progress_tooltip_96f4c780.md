# gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip runtime API

- Module: gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:00:55Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IItemsCache", 
    "MissionProgressTooltip", 
    "MissionProgressTooltipModel", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "fillStringsArray", 
    "getMissionConfigData", 
    "typing"
  ]
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache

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

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_MissionProgressTooltip__itemsCache", 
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

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getCompletedMissionsAmount", 
    "getTotalMissionsAmount", 
    "getVehicles", 
    "getVehiclesType", 
    "setCompletedMissionsAmount", 
    "setTotalMissionsAmount", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.getCompletedMissionsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.getTotalMissionsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.setCompletedMissionsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.setTotalMissionsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl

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

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings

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

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings"
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.fillStringsArray

- Kind: function
- Signature: (strings, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.getMissionConfigData

- Kind: function
- Signature: (mission)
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

- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.getCompletedMissionsAmount (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.getTotalMissionsAmount (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.setCompletedMissionsAmount (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.setTotalMissionsAmount (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.MissionProgressTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.personal_missions_30.tooltips.mission_progress_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:55Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 46 relationships.

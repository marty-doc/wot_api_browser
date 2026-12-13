# gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:14Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IItemsCache", 
    "MAX_SKILLS_EFFICIENCY_XP", 
    "R", 
    "SkillsEfficiencyTooltip", 
    "SkillsEfficiencyTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache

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

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.MAX_SKILLS_EFFICIENCY_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_onLoading", 
    "isShowDiscount", 
    "itemsCache", 
    "skillEfficiency", 
    "tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCurrentXP", 
    "getIsDiscountInformationVisible", 
    "getMaxXP", 
    "getPercent", 
    "setCurrentXP", 
    "setIsDiscountInformationVisible", 
    "setMaxXP", 
    "setPercent"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.getCurrentXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.getIsDiscountInformationVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.getMaxXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.getPercent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.setCurrentXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.setIsDiscountInformationVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.setMaxXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.setPercent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl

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

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings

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

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.getCurrentXP (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.getIsDiscountInformationVisible (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.getMaxXP (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.getPercent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.setCurrentXP (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.setIsDiscountInformationVisible (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.setMaxXP (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel.setPercent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.SkillsEfficiencyTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.skills_efficiency_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:14Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 47 relationships.
